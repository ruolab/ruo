//! Native layout core for Ruo.
//!
//! A faithful port of the flex subset of `ruo.layout._Engine`. The Python box
//! tree is read once per call, laid out in Rust and its frames written back.
//! Any style the port does not cover makes the call return `None`, and the
//! caller runs the Python engine instead, so results never diverge silently.

use std::cell::{Cell, RefCell};
use std::collections::HashMap;
use std::rc::Rc;
use std::sync::atomic::{AtomicU64, Ordering};

use pyo3::exceptions::PyValueError;
use pyo3::intern;
use pyo3::prelude::*;
use pyo3::types::{
    PyBool, PyDict, PyFloat, PyInt, PyList, PyString, PyTuple, PyWeakrefMethods, PyWeakrefReference,
};

/// Parsed styles kept across calls, keyed by the Style object's address and
/// validated by a weak reference: styles are immutable, so a live object
/// never needs parsing twice, and the cache never keeps one alive.
type StyleCache = HashMap<usize, (Py<PyWeakrefReference>, Rc<St>)>;
const STYLE_CACHE_LIMIT: usize = 1 << 15;

thread_local! {
    static STYLE_CACHE: RefCell<StyleCache> = RefCell::new(HashMap::new());
}

fn cached_style(ctx: &Context<'_>, style: &Bound<'_, PyAny>) -> Load<Rc<St>> {
    let key = style.as_ptr() as usize;
    let py = style.py();
    let hit = STYLE_CACHE.with(|cache| {
        cache.borrow().get(&key).and_then(|(weak, parsed)| {
            let alive = weak.bind(py).upgrade()?;
            alive.is(style).then(|| parsed.clone())
        })
    });
    if let Some(parsed) = hit {
        return Ok(parsed);
    }
    let parsed = Rc::new(parse_style(ctx, style)?);
    if let Ok(weak) = PyWeakrefReference::new(style) {
        STYLE_CACHE.with(|cache| {
            let mut cache = cache.borrow_mut();
            if cache.len() >= STYLE_CACHE_LIMIT {
                cache.clear();
            }
            cache.insert(key, (weak.unbind(), parsed.clone()));
        });
    }
    Ok(parsed)
}

static NATIVE_CALLS: AtomicU64 = AtomicU64::new(0);
static FALLBACKS: AtomicU64 = AtomicU64::new(0);

/// A style value the port does not handle: the caller falls back to Python.
struct Unsupported;

type Load<T> = Result<T, Unsupported>;

thread_local! {
    /// Why the current load failed, set by `miss` and read on fallback.
    static MISS_REASON: Cell<&'static str> = const { Cell::new("") };
    /// Fallbacks per reason since the module was loaded (bounded by the
    /// fixed set of `&'static str` reasons).
    static MISS_COUNTS: RefCell<HashMap<&'static str, u64>> = RefCell::new(HashMap::new());
}

/// An `Unsupported` that records *reason* for `fallback_reasons`.
fn miss(reason: &'static str) -> Unsupported {
    MISS_REASON.with(|r| r.set(reason));
    Unsupported
}

/// Count one fallback under the last recorded reason ("other" if none).
fn record_fallback() {
    FALLBACKS.fetch_add(1, Ordering::Relaxed);
    let reason = MISS_REASON.with(|r| r.replace(""));
    let reason = if reason.is_empty() { "other" } else { reason };
    MISS_COUNTS.with(|m| *m.borrow_mut().entry(reason).or_insert(0) += 1);
}

#[derive(Clone, Copy, PartialEq, Debug)]
enum Len {
    None,
    Px(f64),
    Pct(f64),
    /// The string ``"auto"``: margins treat it as an auto margin.
    AutoStr,
    /// The ``AUTO`` sentinel object.
    AutoObj,
    /// Viewport units, as a percentage of the viewport width / height / min / max.
    Vw(f64),
    Vh(f64),
    Vmin(f64),
    Vmax(f64),
    MinContent,
    MaxContent,
    FitContent,
}

impl Len {
    fn or(self, other: Len) -> Len {
        if self == Len::None { other } else { self }
    }
}

#[derive(Clone, Copy, PartialEq, Debug)]
enum Dir {
    Row,
    RowReverse,
    Column,
    ColumnReverse,
}

#[derive(Clone, Copy)]
struct EdgeSpec {
    shorthand: Len,
    horizontal: Len,
    vertical: Len,
    start: Len,
    end: Len,
    top: Len,
    right: Len,
    bottom: Len,
    left: Len,
}

#[derive(Clone, Copy)]
enum FlexSpec {
    None,
    Number(f64),
    Auto,
    NoneKeyword,
    Initial,
}

struct St {
    display_none: bool,
    block: bool,
    grid: bool,
    grid_template: Option<String>,
    column_count: Option<i64>,
    column_width: Len,
    vertical: bool,
    vertical_reverse: bool,
    out_of_flow: Option<String>,
    sticky: bool,
    inset: Len,
    dir: Dir,
    justify: Option<String>,
    align_items: Option<String>,
    align_self: Option<String>,
    align_content: Option<String>,
    float_side: Option<String>,
    clear: Option<String>,
    direction: Option<String>,
    flex: FlexSpec,
    grow: Option<f64>,
    shrink: Option<f64>,
    basis: Len,
    order: i64,
    wrap: Option<String>,
    gap: Len,
    row_gap: Len,
    column_gap: Len,
    padding: EdgeSpec,
    margin: EdgeSpec,
    border_width: Len,
    border: [Len; 4],
    left: Len,
    right: Len,
    top: Len,
    bottom: Len,
    width: Len,
    height: Len,
    min_width: Len,
    max_width: Len,
    min_height: Len,
    max_height: Len,
    content_box: bool,
    aspect: Option<f64>,
    overflow_visible: bool,
}

#[derive(Clone, Copy, PartialEq)]
struct Cons {
    forced_w: Option<f64>,
    forced_h: Option<f64>,
    avail_w: f64,
    avail_h: f64,
    stretch: bool,
}

struct Node<'py> {
    object: Bound<'py, PyAny>,
    style_object: Bound<'py, PyAny>,
    style: Rc<St>,
    text: Option<Bound<'py, PyAny>>,
    children: Vec<usize>,
    fresh: bool,
    frame: Option<[f64; 4]>,
    origin: (f64, f64),
    constraints: Option<Cons>,
    last_size: Option<(f64, f64)>,
    loaded_frame: Option<[f64; 4]>,
    loaded_origin: (f64, f64),
    loaded_constraints: Option<Cons>,
    loaded_size: Option<(f64, f64)>,
}

/// Classes and sentinels of the Python side, passed with every call.
struct Context<'py> {
    frame: Bound<'py, PyAny>,
    size: Bound<'py, PyAny>,
    constraints: Bound<'py, PyAny>,
    percent: Bound<'py, PyAny>,
    auto: Bound<'py, PyAny>,
    min_content: Bound<'py, PyAny>,
    max_content: Bound<'py, PyAny>,
    fit_content: Bound<'py, PyAny>,
}

/// Style fields the Python engine reads but this port does not implement.
const UNSUPPORTED_FIELDS: &[&str] = &[
    "anchorName",
    "gridAutoFlow",
    "gridColumn",
    "gridRow",
    "gridTemplateRows",
    "justifyItems",
    "justifySelf",
    "placeContent",
    "placeItems",
    "positionTryOrder",
    "positionTryStyles",
    "verticalAlign",
];

fn number(value: &Bound<'_, PyAny>) -> Load<Option<f64>> {
    if value.is_instance_of::<PyBool>() {
        return Err(Unsupported);
    }
    if value.is_instance_of::<PyFloat>() || value.is_instance_of::<PyInt>() {
        return value.extract::<f64>().map(Some).map_err(|_| Unsupported);
    }
    Ok(None)
}

/// ``Theme.resolveLength`` for the values the port supports.
fn length(ctx: &Context<'_>, value: &Bound<'_, PyAny>) -> Load<Len> {
    if value.is_none() {
        return Ok(Len::None);
    }
    if let Some(v) = number(value)? {
        return Ok(Len::Px(v));
    }
    if value.is(&ctx.auto) {
        return Ok(Len::AutoObj);
    }
    if value.is(&ctx.min_content) {
        return Ok(Len::MinContent);
    }
    if value.is(&ctx.max_content) {
        return Ok(Len::MaxContent);
    }
    if value.is(&ctx.fit_content) {
        return Ok(Len::FitContent);
    }
    if value.is_instance(&ctx.percent).map_err(|_| Unsupported)? {
        let v: f64 = value
            .getattr(intern!(value.py(), "value"))
            .and_then(|v| v.extract())
            .map_err(|_| Unsupported)?;
        return Ok(Len::Pct(v));
    }
    if value.is_instance_of::<PyString>() {
        let text: String = value.extract().map_err(|_| Unsupported)?;
        let lower = text.trim().to_lowercase();
        if lower.is_empty() {
            return Ok(Len::None);
        }
        if lower == "auto" {
            return Ok(Len::AutoStr);
        }
        match lower.as_str() {
            "min-content" => return Ok(Len::MinContent),
            "max-content" => return Ok(Len::MaxContent),
            "fit-content" => return Ok(Len::FitContent),
            _ => {}
        }
        // CSS math and container units go through the Python parser.
        if lower.contains('(') {
            return Err(miss("length:css-math"));
        }
        if lower.contains("cq") {
            return Err(miss("length:container-unit"));
        }
        let parse = |s: &str| -> Load<f64> {
            let s = s.trim();
            // Python's float() accepts "inf", "nan" and "1_0"; leave those to it.
            if s.is_empty()
                || !s
                    .bytes()
                    .all(|b| b.is_ascii_digit() || b == b'.' || b == b'-' || b == b'+')
            {
                return Err(Unsupported);
            }
            s.parse::<f64>().map_err(|_| Unsupported)
        };
        for (unit, make) in [
            ("dvw", Len::Vw as fn(f64) -> Len),
            ("dvh", Len::Vh),
            ("vmin", Len::Vmin),
            ("vmax", Len::Vmax),
            ("vw", Len::Vw),
            ("vh", Len::Vh),
        ] {
            if let Some(rest) = lower.strip_suffix(unit) {
                return Ok(make(parse(rest)?));
            }
        }
        if ["vw", "vh", "vmin", "vmax"]
            .iter()
            .any(|u| lower.contains(u))
        {
            return Err(miss("length:viewport-unit"));
        }
        if let Some(rest) = lower.strip_suffix("px") {
            return Ok(Len::Px(parse(rest)?));
        }
        if let Some(rest) = lower.strip_suffix("rem") {
            return Ok(Len::Px(parse(rest)? * 16.0));
        }
        if let Some(rest) = lower.strip_suffix("em") {
            return Ok(Len::Px(parse(rest)? * 16.0));
        }
        if let Some(rest) = lower.strip_suffix('%') {
            // A percentage as a string, like the Python engine's Percent.
            return Ok(Len::Pct(parse(rest)?));
        }
        return Err(miss("length:other-unit"));
    }
    Err(miss("length:type"))
}

fn optional_string(value: &Bound<'_, PyAny>) -> Load<Option<String>> {
    if value.is_none() {
        return Ok(None);
    }
    value.extract::<String>().map(Some).map_err(|_| Unsupported)
}

fn field<'py>(style: &Bound<'py, PyAny>, name: &str) -> Load<Bound<'py, PyAny>> {
    style.getattr(name).map_err(|_| Unsupported)
}

fn edge_spec(ctx: &Context<'_>, style: &Bound<'_, PyAny>, prefix: &str) -> Load<EdgeSpec> {
    let get = |suffix: &str| length(ctx, &field(style, &format!("{prefix}{suffix}"))?);
    Ok(EdgeSpec {
        shorthand: get("")?,
        horizontal: get("Horizontal")?,
        vertical: get("Vertical")?,
        start: get("Start")?,
        end: get("End")?,
        top: get("Top")?,
        right: get("Right")?,
        bottom: get("Bottom")?,
        left: get("Left")?,
    })
}

fn parse_style(ctx: &Context<'_>, style: &Bound<'_, PyAny>) -> Load<St> {
    for name in UNSUPPORTED_FIELDS {
        if !field(style, name)?.is_none() {
            return Err(miss(name));
        }
    }
    let display = optional_string(&field(style, "display")?)?;
    let mut is_grid = false;
    let display_none = match display.as_deref() {
        None | Some("flex") => false,
        Some("none") => true,
        Some("grid" | "inline-grid") => {
            is_grid = true;
            false
        }
        Some("block") => false,
        Some("inline-block" | "inline") => return Err(miss("display:inline")),
        Some("contents") => return Err(miss("display:contents")),
        _ => return Err(miss("display:other")),
    };
    let position = optional_string(&field(style, "position")?)?;
    let out_of_flow = match position.as_deref() {
        None | Some("static") | Some("relative") | Some("sticky") => None,
        Some("absolute") => Some("absolute".to_string()),
        Some("fixed") => Some("fixed".to_string()),
        _ => return Err(miss("position:other")),
    };
    let sticky = position.as_deref() == Some("sticky");
    let wrap = optional_string(&field(style, "flexWrap")?)?;
    match wrap.as_deref() {
        None | Some("nowrap") => {}
        Some("wrap") | Some("wrap-reverse") => {}
        _ => return Err(miss("flexWrap")),
    }
    let writing_mode = optional_string(&field(style, "writingMode")?)?;
    let vertical = match writing_mode.as_deref().map(str::trim) {
        None | Some("") | Some("horizontal-tb") => false,
        Some(mode)
            if mode.starts_with("vertical")
                || mode.starts_with("sideways") =>
        {
            true
        }
        _ => return Err(miss("writingMode")),
    };
    let vertical_reverse = vertical
        && writing_mode
            .as_deref()
            .is_some_and(|mode| mode.trim().ends_with("rl"));
    let dir = match optional_string(&field(style, "flexDirection")?)?.as_deref() {
        None | Some("column") => Dir::Column,
        Some("column-reverse") => Dir::ColumnReverse,
        Some("row") => Dir::Row,
        Some("row-reverse") => Dir::RowReverse,
        _ => return Err(Unsupported),
    };
    let order_value = field(style, "order")?;
    let order = if order_value.is_none() {
        0
    } else if order_value.is_instance_of::<PyInt>() && !order_value.is_instance_of::<PyBool>() {
        order_value.extract::<i64>().map_err(|_| Unsupported)?
    } else {
        return Err(Unsupported);
    };
    let flex_value = field(style, "flex")?;
    let flex = if flex_value.is_none() {
        FlexSpec::None
    } else if let Some(v) = number(&flex_value)? {
        FlexSpec::Number(v)
    } else if flex_value.is_instance_of::<PyString>() {
        let text: String = flex_value.extract().map_err(|_| Unsupported)?;
        let token = text.trim().to_lowercase();
        match token.as_str() {
            "auto" => FlexSpec::Auto,
            "none" => FlexSpec::NoneKeyword,
            "initial" => FlexSpec::Initial,
            _ => match token.parse::<f64>() {
                // Python's float() accepts more spellings; keep the common ones.
                Ok(v) if !token.contains(['n', 'i']) => FlexSpec::Number(v),
                _ => return Err(Unsupported),
            },
        }
    } else {
        return Err(Unsupported);
    };
    let opt_number = |name: &str| -> Load<Option<f64>> {
        let value = field(style, name)?;
        if value.is_none() {
            return Ok(None);
        }
        number(&value)?.map(Some).ok_or(Unsupported)
    };
    let basis = length(ctx, &field(style, "flexBasis")?)?;
    let overflow = optional_string(&field(style, "overflow")?)?;
    let box_sizing = optional_string(&field(style, "boxSizing")?)?;
    Ok(St {
        display_none,
        block: display.as_deref() == Some("block"),
        grid: is_grid,
        vertical,
        vertical_reverse,
        out_of_flow,
        sticky,
        inset: length(ctx, &field(style, "inset")?)?,
        column_count: match field(style, "columnCount")? {
            value if value.is_none() => None,
            value => Some(value.extract::<i64>().map_err(|_| Unsupported)?),
        },
        column_width: length(ctx, &field(style, "columnWidth")?)?,
        grid_template: {
            let template = optional_string(&field(style, "gridTemplateColumns")?)?;
            if is_grid {
                // repeat(), minmax(), auto... are not ported: fall back now,
                // never lay out a grid with the wrong tracks.
                if let Some(value) = template.as_deref()
                    && grid_tracks(value, 100.0, 0.0).is_err()
                {
                    return Err(miss("gridTemplate"));
                }
            }
            template
        },
        dir,
        justify: optional_string(&field(style, "justifyContent")?)?,
        align_items: optional_string(&field(style, "alignItems")?)?,
        align_self: optional_string(&field(style, "alignSelf")?)?,
        align_content: optional_string(&field(style, "alignContent")?)?,
        float_side: match optional_string(&field(style, "float")?)?.as_deref() {
            None | Some("none") => None,
            Some("left") => Some("left".to_string()),
            Some("right") => Some("right".to_string()),
            _ => return Err(miss("float")),
        },
        clear: match optional_string(&field(style, "clear")?)?.as_deref() {
            None | Some("none") => None,
            Some("left") => Some("left".to_string()),
            Some("right") => Some("right".to_string()),
            Some("both") => Some("both".to_string()),
            _ => return Err(miss("clear")),
        },
        direction: optional_string(&field(style, "direction")?)?,
        flex,
        grow: opt_number("flexGrow")?,
        shrink: opt_number("flexShrink")?,
        basis,
        order,
        wrap: match wrap.as_deref() {
            Some("wrap") | Some("wrap-reverse") => wrap,
            _ => None,
        },
        gap: length(ctx, &field(style, "gap")?)?,
        row_gap: length(ctx, &field(style, "rowGap")?)?,
        column_gap: length(ctx, &field(style, "columnGap")?)?,
        padding: edge_spec(ctx, style, "padding")?,
        margin: edge_spec(ctx, style, "margin")?,
        border_width: length(ctx, &field(style, "borderWidth")?)?,
        border: [
            length(ctx, &field(style, "borderTopWidth")?)?,
            length(ctx, &field(style, "borderRightWidth")?)?,
            length(ctx, &field(style, "borderBottomWidth")?)?,
            length(ctx, &field(style, "borderLeftWidth")?)?,
        ],
        left: length(ctx, &field(style, "left")?)?,
        right: length(ctx, &field(style, "right")?)?,
        top: length(ctx, &field(style, "top")?)?,
        bottom: length(ctx, &field(style, "bottom")?)?,
        width: length(ctx, &field(style, "width")?)?,
        height: match length(ctx, &field(style, "height")?)? {
            Len::MinContent | Len::MaxContent | Len::FitContent => {
                return Err(miss("height:intrinsic"));
            }
            other => other,
        },
        min_width: length(ctx, &field(style, "minWidth")?)?,
        max_width: length(ctx, &field(style, "maxWidth")?)?,
        min_height: length(ctx, &field(style, "minHeight")?)?,
        max_height: length(ctx, &field(style, "maxHeight")?)?,
        content_box: box_sizing.as_deref() == Some("content-box"),
        aspect: opt_number("aspectRatio")?,
        overflow_visible: matches!(overflow.as_deref(), None | Some("visible")),
    })
}

fn read_cons(value: &Bound<'_, PyAny>) -> Load<Option<Cons>> {
    if value.is_none() {
        return Ok(None);
    }
    let py = value.py();
    let opt = |name: &Bound<'_, PyString>| -> Load<Option<f64>> {
        value
            .getattr(name)
            .and_then(|v| v.extract())
            .map_err(|_| Unsupported)
    };
    Ok(Some(Cons {
        forced_w: opt(intern!(py, "forcedW"))?,
        forced_h: opt(intern!(py, "forcedH"))?,
        avail_w: value
            .getattr(intern!(py, "availW"))
            .and_then(|v| v.extract())
            .map_err(|_| Unsupported)?,
        avail_h: value
            .getattr(intern!(py, "availH"))
            .and_then(|v| v.extract())
            .map_err(|_| Unsupported)?,
        stretch: value
            .getattr(intern!(py, "stretch"))
            .and_then(|v| v.extract())
            .map_err(|_| Unsupported)?,
    }))
}

fn read_frame(value: &Bound<'_, PyAny>) -> Load<Option<[f64; 4]>> {
    if value.is_none() {
        return Ok(None);
    }
    let py = value.py();
    let get = |name: &Bound<'_, PyString>| -> Load<f64> {
        value
            .getattr(name)
            .and_then(|v| v.extract())
            .map_err(|_| Unsupported)
    };
    Ok(Some([
        get(intern!(py, "x"))?,
        get(intern!(py, "y"))?,
        get(intern!(py, "width"))?,
        get(intern!(py, "height"))?,
    ]))
}

fn read_size(value: &Bound<'_, PyAny>) -> Load<Option<(f64, f64)>> {
    if value.is_none() {
        return Ok(None);
    }
    let py = value.py();
    let w = value
        .getattr(intern!(py, "width"))
        .and_then(|v| v.extract())
        .map_err(|_| Unsupported)?;
    let h = value
        .getattr(intern!(py, "height"))
        .and_then(|v| v.extract())
        .map_err(|_| Unsupported)?;
    Ok(Some((w, h)))
}

struct Engine<'py> {
    py: Python<'py>,
    ctx: Context<'py>,
    measure: Bound<'py, PyAny>,
    nodes: Vec<Node<'py>>,
    reuse_clean: bool,
    viewport: (f64, f64),
    intrinsic: HashMap<(usize, u64), f64>,
    min_content: HashMap<(usize, u64), f64>,
    min_content_height_cache: HashMap<(usize, u64), f64>,
}

impl<'py> Engine<'py> {
    fn load(
        &mut self,
        object: &Bound<'py, PyAny>,
        styles: &mut HashMap<usize, Rc<St>>,
    ) -> Load<usize> {
        let py = self.py;
        let style_object = object
            .getattr(intern!(py, "style"))
            .map_err(|_| Unsupported)?;
        let key = style_object.as_ptr() as usize;
        let style = match styles.get(&key) {
            Some(found) => found.clone(),
            None => {
                let parsed = cached_style(&self.ctx, &style_object)?;
                styles.insert(key, parsed.clone());
                parsed
            }
        };
        let text_value = object
            .getattr(intern!(py, "text"))
            .map_err(|_| Unsupported)?;
        let text = if text_value.is_none() {
            None
        } else {
            Some(text_value)
        };
        let fresh: bool = object
            .getattr(intern!(py, "fresh"))
            .and_then(|v| v.extract())
            .map_err(|_| Unsupported)?;
        let frame = read_frame(
            &object
                .getattr(intern!(py, "frame"))
                .map_err(|_| Unsupported)?,
        )?;
        let origin: (f64, f64) = object
            .getattr(intern!(py, "origin"))
            .and_then(|v| v.extract())
            .map_err(|_| Unsupported)?;
        let constraints = read_cons(
            &object
                .getattr(intern!(py, "constraints"))
                .map_err(|_| Unsupported)?,
        )?;
        let last_size = read_size(
            &object
                .getattr(intern!(py, "lastSize"))
                .map_err(|_| Unsupported)?,
        )?;
        let children_value: Vec<Bound<'py, PyAny>> = object
            .getattr(intern!(py, "children"))
            .and_then(|v| v.extract())
            .map_err(|_| Unsupported)?;
        let index = self.nodes.len();
        self.nodes.push(Node {
            object: object.clone(),
            style_object,
            style,
            text,
            children: Vec::new(),
            fresh,
            frame,
            origin,
            constraints,
            last_size,
            loaded_frame: frame,
            loaded_origin: origin,
            loaded_constraints: constraints,
            loaded_size: last_size,
        });
        let mut children = Vec::with_capacity(children_value.len());
        for child in &children_value {
            children.push(self.load(child, styles)?);
        }
        if self.nodes[index].style.block {
            for &child in &children {
                let child_node = &self.nodes[child];
                // Inline flow (text, Text nodes) is not ported: keep the
                // Python engine for those block containers.
                if child_node.text.is_some() {
                    return Err(miss("display:block:text"));
                }
                if child_node
                    .object
                    .getattr("kind")
                    .and_then(|kind| kind.extract::<String>())
                    .is_ok_and(|kind| kind == "Text")
                {
                    return Err(miss("display:block:text"));
                }
            }
        }
        self.nodes[index].children = children;
        Ok(index)
    }

    fn write_back(&self) -> PyResult<()> {
        let py = self.py;
        for node in &self.nodes {
            if node.frame != node.loaded_frame {
                let value = match node.frame {
                    Some([x, y, w, h]) => self.ctx.frame.call1((x, y, w, h))?,
                    None => py.None().into_bound(py),
                };
                node.object.setattr(intern!(py, "frame"), value)?;
            }
            if node.origin != node.loaded_origin {
                node.object.setattr(
                    intern!(py, "origin"),
                    PyTuple::new(py, [node.origin.0, node.origin.1])?,
                )?;
            }
            if node.constraints != node.loaded_constraints
                && let Some(c) = node.constraints
            {
                let value = self
                    .ctx
                    .constraints
                    .call1((c.forced_w, c.forced_h, c.avail_w, c.avail_h, c.stretch))?;
                node.object.setattr(intern!(py, "constraints"), value)?;
            }
            if node.last_size != node.loaded_size
                && let Some((w, h)) = node.last_size
            {
                node.object
                    .setattr(intern!(py, "lastSize"), self.ctx.size.call1((w, h))?)?;
            }
        }
        Ok(())
    }

    // -- helpers ------------------------------------------------------------

    fn len(&self, value: Len, base: f64) -> Option<f64> {
        let (vw, vh) = self.viewport;
        match value {
            Len::Px(v) => Some(v),
            Len::Pct(v) => Some(base * v / 100.0),
            Len::Vw(v) => Some(vw * v / 100.0),
            Len::Vh(v) => Some(vh * v / 100.0),
            Len::Vmin(v) => Some(vw.min(vh) * v / 100.0),
            Len::Vmax(v) => Some(vw.max(vh) * v / 100.0),
            _ => None,
        }
    }

    /// ``_Engine._resolveBoxSize``: evaluated units are floored at zero.
    fn resolve_box_size(
        &mut self,
        value: Len,
        node: usize,
        available: f64,
    ) -> PyResult<Option<f64>> {
        Ok(match value {
            Len::Vw(_) | Len::Vh(_) | Len::Vmin(_) | Len::Vmax(_) => {
                self.len(value, available).map(|v| v.max(0.0))
            }
            Len::MaxContent => Some(self.intrinsic_width(node, available)?),
            Len::MinContent => Some(self.min_content_width(node, available)?),
            Len::FitContent => {
                let min_w = self.min_content_width(node, available)?;
                let max_w = self.intrinsic_width(node, available)?;
                Some(min_w.max(max_w.min(available)))
            }
            _ => self.len(value, available),
        })
    }

    fn edges(&self, spec: &EdgeSpec, base: f64) -> [f64; 4] {
        let sides = [
            (spec.top, spec.vertical, Len::None),
            (spec.right, spec.horizontal, spec.end),
            (spec.bottom, spec.vertical, Len::None),
            (spec.left, spec.horizontal, spec.start),
        ];
        let mut out = [0.0; 4];
        for (slot, (specific, axis, logical)) in out.iter_mut().zip(sides) {
            let value = specific.or(logical).or(axis).or(spec.shorthand);
            *slot = if value == Len::AutoStr {
                0.0
            } else {
                self.len(value, base).unwrap_or(0.0)
            };
        }
        out
    }

    fn border_edges(&self, style: &St, base: f64) -> [f64; 4] {
        let uniform = self.len(style.border_width, base).unwrap_or(0.0).max(0.0);
        let mut out = [0.0; 4];
        for (slot, value) in out.iter_mut().zip(style.border) {
            *slot = if value == Len::None {
                uniform
            } else {
                self.len(value, base).unwrap_or(0.0).max(0.0)
            };
        }
        out
    }

    fn horizontal_extra(&self, style: &St, available: f64) -> f64 {
        let pad = self.edges(&style.padding, available);
        let border = self.border_edges(style, available);
        pad[3] + pad[1] + border[3] + border[1]
    }

    fn auto_margin_sides(&self, style: &St, horizontal: bool) -> (bool, bool) {
        let m = &style.margin;
        let (a, b, axis) = if horizontal {
            (m.left, m.right, m.horizontal)
        } else {
            (m.top, m.bottom, m.vertical)
        };
        let auto = |v: Len| v.or(axis).or(m.shorthand) == Len::AutoStr;
        (auto(a), auto(b))
    }

    fn flex(&self, style: &St) -> (f64, f64, Len) {
        let mut grow = style.grow;
        let mut shrink = style.shrink;
        let mut basis = style.basis;
        let auto_basis = |b: Len| if b == Len::None { Len::AutoStr } else { b };
        match style.flex {
            FlexSpec::None => {}
            FlexSpec::Number(value) => {
                if value > 0.0 {
                    grow = Some(grow.unwrap_or(value));
                    shrink = Some(shrink.unwrap_or(1.0));
                    if basis == Len::None {
                        basis = Len::Px(0.0);
                    }
                } else {
                    grow = Some(grow.unwrap_or(0.0));
                    shrink = Some(shrink.unwrap_or(1.0));
                    basis = auto_basis(basis);
                }
            }
            FlexSpec::Auto => {
                grow = Some(1.0);
                shrink = Some(1.0);
                basis = Len::AutoStr;
            }
            FlexSpec::NoneKeyword => {
                grow = Some(0.0);
                shrink = Some(0.0);
                basis = Len::AutoStr;
            }
            FlexSpec::Initial => {
                grow = Some(0.0);
                shrink = Some(1.0);
                basis = Len::AutoStr;
            }
        }
        (
            grow.unwrap_or(0.0),
            shrink.unwrap_or(1.0),
            auto_basis(basis),
        )
    }

    fn clamp(&self, mut value: f64, style: &St, base: f64, width: bool) -> f64 {
        let (low, high) = if width {
            (
                self.len(style.min_width, base),
                self.len(style.max_width, base),
            )
        } else {
            (
                self.len(style.min_height, base),
                self.len(style.max_height, base),
            )
        };
        if let Some(low) = low {
            value = value.max(low);
        }
        if let Some(high) = high {
            value = value.min(high);
        }
        value
    }

    fn measure(&self, node: usize, max_width: Option<f64>) -> PyResult<(f64, f64)> {
        let py = self.py;
        let item = &self.nodes[node];
        let text = item.text.as_ref().expect("text node");
        let result = match max_width {
            Some(w) => self.measure.call1((text, &item.style_object, w))?,
            None => self.measure.call1((text, &item.style_object, 0))?,
        };
        Ok((
            result.getattr(intern!(py, "width"))?.extract()?,
            result.getattr(intern!(py, "height"))?.extract()?,
        ))
    }

    fn is_text_leaf(&self, node: usize) -> bool {
        self.nodes[node].text.is_some() && self.nodes[node].children.is_empty()
    }

    fn intrinsic_width(&mut self, node: usize, available: f64) -> PyResult<f64> {
        let key = (node, available.to_bits());
        if let Some(found) = self.intrinsic.get(&key) {
            return Ok(*found);
        }
        let value = self.compute_intrinsic_width(node, available)?;
        self.intrinsic.insert(key, value);
        Ok(value)
    }

    fn compute_intrinsic_width(&mut self, node: usize, available: f64) -> PyResult<f64> {
        let style = self.nodes[node].style.clone();
        let extra = self.horizontal_extra(&style, available);
        if self.is_text_leaf(node) {
            return Ok(self.measure(node, None)?.0 + extra);
        }
        let mut widths = Vec::new();
        for child in self.nodes[node].children.clone() {
            let cs = self.nodes[child].style.clone();
            if cs.display_none {
                continue;
            }
            let w = match self.len(cs.width, available) {
                Some(w) => w,
                None => self.intrinsic_width(child, available)?,
            };
            let m = self.edges(&cs.margin, available);
            widths.push(w + m[1] + m[3]);
        }
        if widths.is_empty() {
            return Ok(extra);
        }
        if matches!(style.dir, Dir::Row | Dir::RowReverse) {
            let gap = self
                .len(style.column_gap.or(style.gap), available)
                .unwrap_or(0.0);
            return Ok(widths.iter().sum::<f64>()
                + gap * (widths.len().saturating_sub(1)) as f64
                + extra);
        }
        Ok(widths.iter().cloned().fold(f64::NEG_INFINITY, f64::max) + extra)
    }

    fn min_content_width(&mut self, node: usize, available: f64) -> PyResult<f64> {
        let key = (node, available.to_bits());
        if let Some(found) = self.min_content.get(&key) {
            return Ok(*found);
        }
        let value = self.compute_min_content_width(node, available)?;
        self.min_content.insert(key, value);
        Ok(value)
    }

    fn compute_min_content_width(&mut self, node: usize, available: f64) -> PyResult<f64> {
        let style = self.nodes[node].style.clone();
        let extra = self.horizontal_extra(&style, available);
        if self.is_text_leaf(node) {
            let py = self.py;
            let item = &self.nodes[node];
            let text = item.text.as_ref().expect("text node");
            let words: Vec<Bound<'py, PyAny>> =
                text.call_method0(intern!(py, "split"))?.extract()?;
            let mut widest = 0.0f64;
            for (index, word) in words.iter().enumerate() {
                let size = self.measure.call1((word, &item.style_object, 0))?;
                let width: f64 = size.getattr(intern!(py, "width"))?.extract()?;
                widest = if index == 0 { width } else { widest.max(width) };
            }
            return Ok(widest + extra);
        }
        let mut widths = Vec::new();
        for child in self.nodes[node].children.clone() {
            let cs = self.nodes[child].style.clone();
            if cs.display_none {
                continue;
            }
            let explicit = self.len(cs.width, available);
            let minimum = self.min_content_width(child, available)?;
            let m = self.edges(&cs.margin, available);
            let used = match explicit {
                None => minimum,
                Some(e) => e.min(minimum),
            };
            widths.push(used + m[1] + m[3]);
        }
        if widths.is_empty() {
            return Ok(extra);
        }
        if matches!(style.dir, Dir::Row | Dir::RowReverse) {
            return Ok(widths.iter().sum::<f64>() + extra);
        }
        Ok(widths.iter().cloned().fold(f64::NEG_INFINITY, f64::max) + extra)
    }

    fn automatic_min_width(&mut self, node: usize, available: f64) -> PyResult<f64> {
        let style = self.nodes[node].style.clone();
        if !style.overflow_visible {
            return Ok(0.0);
        }
        let content = self.min_content_width(node, available)?;
        Ok(match self.resolve_box_size(style.width, node, available)? {
            Some(specified) => specified.min(content),
            None => content,
        })
    }

    /// The shortest a box can be without overflowing its content.
    fn min_content_height(&mut self, node: usize, available: f64) -> PyResult<f64> {
        let key = (node, available.to_bits());
        if let Some(found) = self.min_content_height_cache.get(&key) {
            return Ok(*found);
        }
        let value = self.compute_min_content_height(node, available)?;
        self.min_content_height_cache.insert(key, value);
        Ok(value)
    }

    fn compute_min_content_height(&mut self, node: usize, available: f64) -> PyResult<f64> {
        if self.is_text_leaf(node) {
            return Ok(self.measure(node, None)?.1);
        }
        let mut heights: Vec<f64> = Vec::new();
        for child in self.nodes[node].children.clone() {
            let cs = self.nodes[child].style.clone();
            if cs.display_none {
                continue;
            }
            let explicit = self.len(cs.height, available);
            let minimum = self.min_content_height(child, available)?;
            let m = self.edges(&cs.margin, available);
            let used = match explicit {
                None => minimum,
                Some(e) => e.min(minimum),
            };
            heights.push(used + m[0] + m[2]);
        }
        let style = self.nodes[node].style.clone();
        Ok(if matches!(style.dir, Dir::Column | Dir::ColumnReverse) {
            heights.iter().sum()
        } else {
            heights.iter().cloned().fold(0.0f64, f64::max)
        })
    }

    fn align_name(value: Option<&str>) -> String {
        let Some(value) = value else {
            return "stretch".to_string();
        };
        let v = value.trim().to_lowercase();
        match v.as_str() {
            "start" | "self-start" => "flex-start".to_string(),
            "end" | "self-end" => "flex-end".to_string(),
            "normal" => "stretch".to_string(),
            _ => v,
        }
    }

    fn justify(mode: &str, free: f64, count: usize) -> (f64, f64) {
        if free <= 0.0 || count == 0 {
            return (0.0, 0.0);
        }
        let mode = Self::align_name(Some(mode));
        let n = count as f64;
        match mode.as_str() {
            "center" => (free / 2.0, 0.0),
            "flex-end" | "end" | "right" => (free, 0.0),
            "space-between" if count > 1 => (0.0, free / (n - 1.0)),
            "space-around" => (free / n / 2.0, free / n),
            "space-evenly" => (free / (n + 1.0), free / (n + 1.0)),
            _ => (0.0, 0.0),
        }
    }

    // -- main ---------------------------------------------------------------

    #[allow(clippy::too_many_arguments)]
    fn place(
        &mut self,
        node: usize,
        x: f64,
        y: f64,
        forced_w: Option<f64>,
        forced_h: Option<f64>,
        avail_w: f64,
        avail_h: f64,
        stretch: bool,
    ) -> PyResult<(f64, f64)> {
        let constraints = Cons {
            forced_w,
            forced_h,
            avail_w,
            avail_h,
            stretch,
        };
        let item = &self.nodes[node];
        if self.reuse_clean
            && !item.fresh
            && item.last_size.is_some()
            && item.frame.is_some()
            && item.constraints == Some(constraints)
        {
            return Ok(self.place_measured(node, x, y, None));
        }
        self.nodes[node].origin = (x, y);
        self.nodes[node].constraints = Some(constraints);
        let size = self.compute_box(node, x, y, forced_w, forced_h, avail_w, avail_h, stretch)?;
        // CSS relative offset: shifts the box visually without moving its
        // siblings (the Python engine's _applyRelativeOffset). Out-of-flow and
        // sticky boxes resolve their insets elsewhere.
        let style = self.nodes[node].style.clone();
        let in_flow = style.out_of_flow.is_none() && !style.sticky;
        let dx = if !in_flow {
            0.0
        } else if let Some(value) = self.len(style.left, avail_w) {
            value
        } else if let Some(value) = self.len(style.right, avail_w) {
            -value
        } else {
            0.0
        };
        let dy = if !in_flow {
            0.0
        } else if let Some(value) = self.len(style.top, avail_h) {
            value
        } else if let Some(value) = self.len(style.bottom, avail_h) {
            -value
        } else {
            0.0
        };
        if dx != 0.0 || dy != 0.0 {
            self.translate(node, dx, dy, false);
        }
        self.nodes[node].last_size = Some(size);
        Ok(size)
    }

    fn place_measured(&mut self, node: usize, x: f64, y: f64, forced_h: Option<f64>) -> (f64, f64) {
        let (ox, oy) = self.nodes[node].origin;
        let dx = x - ox;
        let dy = y - oy;
        if dx != 0.0 || dy != 0.0 {
            self.translate(node, dx, dy, true);
        }
        let size = self.nodes[node].last_size.unwrap_or((0.0, 0.0));
        if let Some(h) = forced_h {
            let previous = self.nodes[node].constraints;
            self.nodes[node].constraints = Some(Cons {
                forced_w: previous.and_then(|c| c.forced_w),
                forced_h: Some(h),
                avail_w: previous.map_or(0.0, |c| c.avail_w),
                avail_h: previous.map_or(0.0, |c| c.avail_h),
                stretch: previous.is_some_and(|c| c.stretch),
            });
        }
        size
    }

    fn translate(&mut self, node: usize, dx: f64, dy: f64, update_origin: bool) {
        if let Some(frame) = self.nodes[node].frame.as_mut() {
            frame[0] += dx;
            frame[1] += dy;
        }
        if update_origin {
            let origin = &mut self.nodes[node].origin;
            *origin = (origin.0 + dx, origin.1 + dy);
        }
        for child in self.nodes[node].children.clone() {
            self.translate(child, dx, dy, update_origin);
        }
    }

    #[allow(clippy::too_many_arguments)]
    fn compute_box(
        &mut self,
        node: usize,
        x: f64,
        y: f64,
        forced_w: Option<f64>,
        forced_h: Option<f64>,
        avail_w: f64,
        avail_h: f64,
        stretch: bool,
    ) -> PyResult<(f64, f64)> {
        let style = self.nodes[node].style.clone();
        if style.display_none {
            self.nodes[node].frame = Some([x, y, 0.0, 0.0]);
            return Ok((0.0, 0.0));
        }
        let pad = self.edges(&style.padding, avail_w);
        let border = self.border_edges(&style, avail_w);
        let extra_w = pad[3] + pad[1] + border[3] + border[1];
        let extra_h = pad[0] + pad[2] + border[0] + border[2];

        let mut width = match forced_w {
            Some(w) => Some(w),
            None => self.resolve_box_size(style.width, node, avail_w)?,
        };
        if width.is_none() && stretch {
            width = Some(avail_w);
        }
        let mut height =
            if forced_h.is_none() && avail_h <= 0.0 && matches!(style.height, Len::Pct(_)) {
                None
            } else {
                match forced_h {
                    Some(h) => Some(h),
                    None => self.resolve_box_size(style.height, node, avail_h)?,
                }
            };
        let adjust = |value: Option<f64>, extra: f64| {
            value.map(|v| if style.content_box { v + extra } else { v })
        };
        if forced_w.is_none() {
            width = adjust(width, extra_w);
        }
        if forced_h.is_none() {
            height = adjust(height, extra_h);
        }
        if let Some(ratio) = style.aspect {
            match (width, height) {
                (Some(w), None) => height = Some(w / ratio),
                (None, Some(h)) => width = Some(h * ratio),
                _ => {}
            }
        }
        if let Some(w) = width {
            width = Some(self.clamp(w, &style, avail_w, true));
        }
        if let Some(h) = height {
            height = Some(self.clamp(h, &style, avail_h, false));
        }
        let content_w = (width.map_or(avail_w, |w| w - extra_w)).max(0.0);
        let mut content_h = height.map(|h| (h - extra_h).max(0.0));
        if content_h.is_none()
            && let Some(minimum) = self.len(style.min_height, avail_h)
        {
            // An auto height bounded by min-height is definite for the
            // children: the browser lets flex items grow and stretch into it
            // (the root's min-height: 100dvh is the common case).
            content_h = Some((minimum - extra_h).max(0.0));
        }

        if self.is_text_leaf(node) {
            let measured = self.measure(node, Some(content_w))?;
            let w =
                width.unwrap_or_else(|| self.clamp(measured.0 + extra_w, &style, avail_w, true));
            let h =
                height.unwrap_or_else(|| self.clamp(measured.1 + extra_h, &style, avail_h, false));
            self.nodes[node].frame = Some([x, y, w, h]);
            return Ok((w, h));
        }

        let inner_x = x + pad[3] + border[3];
        let inner_y = y + pad[0] + border[0];
        for child in self.nodes[node].children.clone() {
            if self.nodes[child].style.display_none {
                self.nodes[child].frame = Some([0.0, 0.0, 0.0, 0.0]);
            }
        }
        let (used_w, used_h) = self.flow(node, inner_x, inner_y, content_w, content_h)?;
        let w = width.unwrap_or_else(|| self.clamp(used_w + extra_w, &style, avail_w, true));
        let h = height.unwrap_or_else(|| self.clamp(used_h + extra_h, &style, avail_h, false));
        self.nodes[node].frame = Some([x, y, w, h]);
        self.out_of_flow(node, [x, y, w, h], border)?;
        Ok((w, h))
    }

    /// ``_Engine._outOfFlow``: position absolute/fixed children.
    fn out_of_flow(&mut self, node: usize, frame: [f64; 4], border: [f64; 4]) -> PyResult<()> {
        for child in self.nodes[node].children.clone() {
            let style = self.nodes[child].style.clone();
            let Some(kind) = style.out_of_flow.clone() else {
                continue;
            };
            if style.display_none {
                continue;
            }
            let (cx, cy, cw, ch) = if kind == "fixed" {
                (0.0, 0.0, self.viewport.0, self.viewport.1)
            } else {
                (
                    frame[0] + border[3],
                    frame[1] + border[0],
                    (frame[2] - border[3] - border[1]).max(0.0),
                    (frame[3] - border[0] - border[2]).max(0.0),
                )
            };
            let left = self.len(style.left.or(style.inset), cw);
            let right = self.len(style.right.or(style.inset), cw);
            let top = self.len(style.top.or(style.inset), ch);
            let bottom = self.len(style.bottom.or(style.inset), ch);
            let mut width = self.len(style.width, cw);
            let mut height = self.len(style.height, ch);
            if width.is_none()
                && let (Some(left_v), Some(right_v)) = (left, right)
            {
                width = Some((cw - left_v - right_v).max(0.0));
            }
            if height.is_none()
                && let (Some(top_v), Some(bottom_v)) = (top, bottom)
            {
                height = Some((ch - top_v - bottom_v).max(0.0));
            }
            let m = self.edges(&style.margin, cw);
            let mut child_x = cx + left.unwrap_or(0.0) + m[3];
            let mut child_y = cy + top.unwrap_or(0.0) + m[0];
            if left.is_none()
                && let (Some(right_v), Some(width_v)) = (right, width)
            {
                child_x = cx + cw - right_v - width_v - m[1];
            }
            if top.is_none()
                && let (Some(bottom_v), Some(height_v)) = (bottom, height)
            {
                child_y = cy + ch - bottom_v - height_v - m[2];
            }
            self.place(child, child_x, child_y, width, height, cw, ch, false)?;
        }
        Ok(())
    }

    fn flow(
        &mut self,
        node: usize,
        x: f64,
        y: f64,
        content_w: f64,
        content_h: Option<f64>,
    ) -> PyResult<(f64, f64)> {
        let style = self.nodes[node].style.clone();
        let mut items: Vec<usize> = self.nodes[node]
            .children
            .iter()
            .copied()
            .filter(|&child| {
                !self.nodes[child].style.display_none
                    && self.nodes[child].style.out_of_flow.is_none()
            })
            .collect();
        items.sort_by_key(|&child| self.nodes[child].style.order);
        let row_gap = self
            .len(style.row_gap.or(style.gap), content_w)
            .unwrap_or(0.0);
        let col_gap = self
            .len(style.column_gap.or(style.gap), content_w)
            .unwrap_or(0.0);
        if style.block && (style.column_count.is_some() || style.column_width != Len::None) {
            return self.multi_column(node, &items, x, y, content_w, content_h, col_gap);
        }
        if style.block
            && items.iter().any(|&child| {
                matches!(
                    self.nodes[child].style.float_side.as_deref(),
                    Some("left") | Some("right")
                )
            })
        {
            return self.column_with_floats(node, &items, x, y, content_w, content_h, row_gap);
        }
        if style.grid {
            return self.grid(node, &items, x, y, content_w, content_h);
        }
        // In vertical writing modes the block axis is horizontal: a block
        // container flows in a row, mirrored for right-to-left modes.
        let reverse = style.vertical && style.vertical_reverse;
        let dir = if style.vertical && style.block {
            Dir::Row
        } else {
            style.dir
        };
        if matches!(dir, Dir::Row | Dir::RowReverse) {
            if style
                .wrap
                .as_deref()
                .is_some_and(|value| value.starts_with("wrap"))
            {
                return self.row_wrap(node, &items, x, y, content_w, content_h, col_gap, row_gap);
            }
            return self.row(node, &items, x, y, content_w, content_h, col_gap, reverse);
        }
        if style
            .wrap
            .as_deref()
            .is_some_and(|value| value.starts_with("wrap"))
            && let Some(ch) = content_h
        {
            return self.column_wrap(node, &items, x, y, content_w, ch, row_gap, col_gap);
        }
        self.column(node, &items, x, y, content_w, content_h, row_gap)
    }

    /// ``_Engine._multiColumn``: CSS multi-column layout, items balanced.
    #[allow(clippy::too_many_arguments)]
    fn multi_column(
        &mut self,
        node: usize,
        items: &[usize],
        x: f64,
        y: f64,
        content_w: f64,
        content_h: Option<f64>,
        gap: f64,
    ) -> PyResult<(f64, f64)> {
        let style = self.nodes[node].style.clone();
        let mut count = style.column_count.unwrap_or(0);
        let column_width = self.len(style.column_width, content_w);
        if count <= 0
            && let Some(cw) = column_width
        {
            count = (((content_w + gap) / (cw + gap)) as i64).max(1);
        }
        let count = count.max(1) as usize;
        if count == 1 {
            return self.column(node, items, x, y, content_w, content_h, 0.0);
        }
        let width = ((content_w - gap * (count - 1) as f64) / count as f64).max(0.0);

        let mut heights: Vec<f64> = Vec::with_capacity(items.len());
        for &child in items {
            let measured = self.column(node, &[child], 0.0, 0.0, width, None, 0.0)?.1;
            heights.push(measured);
        }
        let total: f64 = heights.iter().sum();
        let target = total / count as f64;
        let mut columns: Vec<Vec<usize>> = Vec::new();
        let mut current: Vec<usize> = Vec::new();
        let mut used = 0.0f64;
        for (index, height) in heights.iter().enumerate() {
            current.push(index);
            used += height;
            if used >= target && columns.len() < count - 1 {
                columns.push(std::mem::take(&mut current));
                used = 0.0;
            }
        }
        if !current.is_empty() {
            columns.push(current);
        }

        let mut tallest = 0.0f64;
        for (column_index, indexes) in columns.iter().enumerate() {
            let column_x = x + column_index as f64 * (width + gap);
            let mut cursor = y;
            for &item_index in indexes {
                let child = items[item_index];
                let size = self.place(
                    child,
                    column_x,
                    cursor,
                    Some(width),
                    None,
                    width,
                    content_h.unwrap_or(0.0),
                    false,
                )?;
                cursor += size.1;
            }
            tallest = tallest.max(cursor - y);
        }
        Ok((content_w, tallest))
    }

    /// ``_Engine._columnWithFloats``: block flow with left/right floats.
    #[allow(clippy::too_many_arguments)]
    fn column_with_floats(
        &mut self,
        _node: usize,
        items: &[usize],
        x: f64,
        y: f64,
        content_w: f64,
        content_h: Option<f64>,
        main_gap: f64,
    ) -> PyResult<(f64, f64)> {
        // (side, [x, y, width, height]) of every float placed so far.
        let mut floats: Vec<(String, [f64; 4])> = Vec::new();
        let mut cursor = y;
        let mut max_right = 0.0f64;

        for &child in items {
            let style = self.nodes[child].style.clone();
            let m = self.edges(&style.margin, content_w);
            let side = style.float_side.clone();
            if matches!(side.as_deref(), Some("left") | Some("right")) {
                let side = side.unwrap_or_default();
                let mut width = match self.resolve_box_size(style.width, child, content_w)? {
                    Some(value) => value,
                    None => self.intrinsic_width(child, content_w)?,
                };
                width = width.min(content_w - m[3] - m[1]).max(0.0);
                let mut top = cursor;
                let same_side_bottom = floats
                    .iter()
                    .filter(|(float_side, frame)| *float_side == side && frame[1] + frame[3] > top)
                    .map(|(_, frame)| frame[1] + frame[3])
                    .reduce(f64::max);
                if let Some(bottom) = same_side_bottom {
                    top = top.max(bottom);
                }
                let left_offset: f64 = floats
                    .iter()
                    .filter(|(float_side, frame)| float_side == "left" && frame[1] + frame[3] > top)
                    .map(|(_, frame)| frame[2])
                    .sum();
                let right_offset: f64 = floats
                    .iter()
                    .filter(|(float_side, frame)| float_side == "right" && frame[1] + frame[3] > top)
                    .map(|(_, frame)| frame[2])
                    .sum();
                let float_x = if side == "left" {
                    x + left_offset + m[3]
                } else {
                    x + content_w - width - right_offset - m[1]
                };
                let size = self.place(
                    child,
                    float_x,
                    top + m[0],
                    Some(width),
                    None,
                    content_w,
                    content_h.unwrap_or(0.0),
                    false,
                )?;
                floats.push((side, [float_x, top + m[0], size.0, size.1 + m[2]]));
                max_right = max_right.max(float_x + size.0 + m[1]);
                continue;
            }

            let clear = style.clear.as_deref();
            if matches!(clear, Some("left") | Some("both")) {
                let bottom = floats
                    .iter()
                    .filter(|(float_side, _)| float_side == "left")
                    .map(|(_, frame)| frame[1] + frame[3])
                    .reduce(f64::max);
                if let Some(bottom) = bottom {
                    cursor = cursor.max(bottom);
                }
            }
            if matches!(clear, Some("right") | Some("both")) {
                let bottom = floats
                    .iter()
                    .filter(|(float_side, _)| float_side == "right")
                    .map(|(_, frame)| frame[1] + frame[3])
                    .reduce(f64::max);
                if let Some(bottom) = bottom {
                    cursor = cursor.max(bottom);
                }
            }

            let mut left_width = 0.0f64;
            let mut right_width = 0.0f64;
            for (float_side, frame) in &floats {
                if frame[1] <= cursor && cursor < frame[1] + frame[3] {
                    if float_side == "left" {
                        left_width += frame[2];
                    } else {
                        right_width += frame[2];
                    }
                }
            }
            let available = (content_w - left_width - right_width).max(0.0);
            let explicit = self.resolve_box_size(style.width, child, content_w)?;
            let width = match explicit {
                Some(value) => value.min((available - m[3] - m[1]).max(0.0)),
                None => (available - m[3] - m[1]).max(0.0),
            };
            let size = self.place(
                child,
                x + left_width + m[3],
                cursor + m[0],
                Some(width),
                None,
                content_w,
                content_h.unwrap_or(0.0),
                false,
            )?;
            cursor += m[0] + size.1 + m[2] + main_gap;
            max_right = max_right.max(left_width + m[3] + size.0 + m[1]);
        }

        let float_bottom = floats
            .iter()
            .map(|(_, frame)| frame[1] + frame[3])
            .fold(y, f64::max);
        let total_height = (cursor - main_gap).max(float_bottom) - y;
        Ok((max_right, total_height))
    }

    /// ``_Engine._grid`` for 1x1 auto-placed items with simple column tracks.
    fn grid(
        &mut self,
        node: usize,
        items: &[usize],
        x: f64,
        y: f64,
        content_w: f64,
        content_h: Option<f64>,
    ) -> PyResult<(f64, f64)> {
        let style = self.nodes[node].style.clone();
        let col_gap = self
            .len(style.column_gap.or(style.gap), content_w)
            .unwrap_or(0.0);
        let mut row_gap = self.len(style.row_gap.or(style.gap), content_w).unwrap_or(0.0);
        let tracks = grid_tracks(
            style.grid_template.as_deref().unwrap_or(""),
            content_w,
            col_gap,
        )
        .unwrap_or_else(|_| vec![content_w]);
        let columns = tracks.len().max(1);
        let rows = items.len().div_ceil(columns).max(1);
        let align = Self::align_name(style.align_items.as_deref());
        // justifyItems is not ported (rejected at load): stretch is the default.
        let justify = "stretch".to_string();

        struct Cell {
            child: usize,
            row: usize,
            column: usize,
            width: f64,
            height: f64,
            margin: [f64; 4],
        }
        let mut records: Vec<Cell> = Vec::with_capacity(items.len());
        let mut row_heights: Vec<f64> = vec![0.0; rows];
        for (index, &child) in items.iter().enumerate() {
            let row = index / columns;
            let column = index % columns;
            let cell_w = tracks[column];
            let cs = self.nodes[child].style.clone();
            let margin = self.edges(&cs.margin, cell_w);
            let explicit = self.resolve_box_size(cs.width, child, cell_w)?;
            let width = match explicit {
                None => (cell_w - margin[3] - margin[1]).max(0.0),
                Some(value) => value.min((cell_w - margin[3] - margin[1]).max(0.0)),
            };
            let height = self
                .place(child, 0.0, 0.0, Some(width), None, cell_w, content_h.unwrap_or(0.0), false)?
                .1;
            row_heights[row] = row_heights[row].max(height + margin[0] + margin[2]);
            records.push(Cell {
                child,
                row,
                column,
                width,
                height,
                margin,
            });
        }

        let total_h: f64 =
            row_heights.iter().sum::<f64>() + row_gap * rows.saturating_sub(1) as f64;
        let mut offset_y = 0.0f64;
        if let Some(ch) = content_h {
            if style.align_content.is_none() && ch > total_h && !row_heights.is_empty() {
                // CSS default align-content: normal behaves as stretch for grid.
                let share = (ch - total_h) / row_heights.len() as f64;
                for height in row_heights.iter_mut() {
                    *height += share;
                }
            }
            let total: f64 =
                row_heights.iter().sum::<f64>() + row_gap * rows.saturating_sub(1) as f64;
            let (offset, extra) = Self::justify(
                style.align_content.as_deref().unwrap_or("start"),
                ch - total,
                row_heights.len(),
            );
            offset_y = offset;
            row_gap += extra;
        }
        let total_w: f64 = tracks.iter().sum::<f64>() + col_gap * columns.saturating_sub(1) as f64;
        let (offset_x, extra_col) = Self::justify(
            style.justify.as_deref().unwrap_or("start"),
            content_w - total_w,
            columns,
        );
        let col_gap = col_gap + extra_col;

        let mut track_x: Vec<f64> = Vec::with_capacity(tracks.len());
        let mut cursor_x = x + offset_x;
        for track in &tracks {
            track_x.push(cursor_x);
            cursor_x += track + col_gap;
        }
        let mut row_y: Vec<f64> = Vec::with_capacity(row_heights.len());
        let mut cursor_y = y + offset_y;
        for row_h in &row_heights {
            row_y.push(cursor_y);
            cursor_y += row_h + row_gap;
        }

        for record in records {
            let child = record.child;
            let cs = self.nodes[child].style.clone();
            let cell_w = tracks[record.column];
            let cell_x = track_x[record.column];
            let cell_y = row_y[record.row];
            let row_h = row_heights[record.row];
            let item_align =
                Self::align_name(Some(cs.align_self.as_deref().unwrap_or(align.as_str())));
            let _ = justify;
            let child_x = cell_x + record.margin[3];
            if item_align == "stretch" && cs.height == Len::None {
                let final_h = (row_h - record.margin[0] - record.margin[2]).max(0.0);
                if final_h == record.height {
                    self.place_measured(child, child_x, cell_y + record.margin[0], Some(final_h));
                } else {
                    self.place(
                        child,
                        child_x,
                        cell_y + record.margin[0],
                        Some(record.width),
                        Some(final_h),
                        cell_w,
                        content_h.unwrap_or(0.0),
                        false,
                    )?;
                }
            } else if item_align == "center" {
                let child_y = cell_y
                    + record.margin[0]
                    + (row_h - record.margin[0] - record.margin[2] - record.height) / 2.0;
                self.place_measured(child, child_x, child_y, Some(record.height));
            } else if item_align == "flex-end" {
                let child_y = cell_y + row_h - record.margin[2] - record.height;
                self.place_measured(child, child_x, child_y, Some(record.height));
            } else {
                self.place_measured(child, child_x, cell_y + record.margin[0], Some(record.height));
            }
        }
        Ok((
            content_w,
            content_h.unwrap_or(
                row_heights.iter().sum::<f64>() + row_gap * row_heights.len().saturating_sub(1) as f64,
            ),
        ))
    }

    #[allow(clippy::too_many_arguments)]
    fn column_wrap(
        &mut self,
        node: usize,
        items: &[usize],
        x: f64,
        y: f64,
        content_w: f64,
        content_h: f64,
        main_gap: f64,
        cross_gap: f64,
    ) -> PyResult<(f64, f64)> {
        let mut widths: Vec<f64> = Vec::with_capacity(items.len());
        let mut heights: Vec<f64> = Vec::with_capacity(items.len());
        for &child in items {
            let style = self.nodes[child].style.clone();
            let m = self.edges(&style.margin, content_w);
            let mut width = self.resolve_box_size(style.width, child, content_w)?;
            if width.is_none() {
                width = Some(self.intrinsic_width(child, content_w)?);
            }
            let width = self
                .clamp(width.unwrap_or(0.0), &style, content_w, true)
                .max(0.0);
            let measured = self
                .place(child, 0.0, 0.0, Some(width), None, content_w, content_h, false)?
                .1;
            widths.push(width + m[3] + m[1]);
            heights.push(measured + m[0] + m[2]);
        }
        let mut columns: Vec<Vec<usize>> = Vec::new();
        let mut current: Vec<usize> = Vec::new();
        let mut used = 0.0f64;
        for (index, &outer) in heights.iter().enumerate() {
            let extra = if current.is_empty() { 0.0 } else { main_gap };
            if !current.is_empty() && used + extra + outer > content_h {
                columns.push(std::mem::take(&mut current));
                used = 0.0;
            }
            current.push(index);
            used += extra + outer;
        }
        if !current.is_empty() {
            columns.push(current);
        }
        if self.nodes[node].style.wrap.as_deref() == Some("wrap-reverse") {
            columns.reverse();
        }

        let mut column_widths: Vec<f64> = columns
            .iter()
            .map(|column| {
                column
                    .iter()
                    .map(|&index| widths[index])
                    .fold(0.0f64, f64::max)
            })
            .collect();
        let mut cross_gap = cross_gap;
        let mut total_w = column_widths.iter().sum::<f64>()
            + cross_gap * columns.len().saturating_sub(1) as f64;
        let style = self.nodes[node].style.clone();
        if style.align_content.is_none() && content_w > total_w && !column_widths.is_empty() {
            // CSS default align-content: normal behaves as stretch: the extra
            // cross space is shared by the columns.
            let share = (content_w - total_w) / column_widths.len() as f64;
            for column_w in column_widths.iter_mut() {
                *column_w += share;
            }
            total_w = content_w;
        }
        let (offset_x, extra) = Self::justify(
            style.align_content.as_deref().unwrap_or("start"),
            content_w - total_w,
            column_widths.len(),
        );
        cross_gap += extra;
        let mut cursor = x + offset_x;
        for (column, column_w) in columns.iter().zip(column_widths.iter()) {
            let column_items: Vec<usize> = column.iter().map(|&index| items[index]).collect();
            self.column(
                node,
                &column_items,
                cursor,
                y,
                *column_w,
                Some(content_h),
                main_gap,
            )?;
            cursor += column_w + cross_gap;
        }
        Ok((content_w, content_h))
    }

    #[allow(clippy::too_many_arguments)]
    fn row_wrap(
        &mut self,
        node: usize,
        items: &[usize],
        x: f64,
        y: f64,
        content_w: f64,
        content_h: Option<f64>,
        main_gap: f64,
        cross_gap: f64,
    ) -> PyResult<(f64, f64)> {
        let mut margins: Vec<[f64; 4]> = Vec::with_capacity(items.len());
        let mut bases: Vec<f64> = Vec::with_capacity(items.len());
        for &child in items {
            let style = self.nodes[child].style.clone();
            margins.push(self.edges(&style.margin, content_w));
            bases.push(self.flex_base(child, content_w)?);
        }
        let mut lines: Vec<Vec<usize>> = Vec::new();
        let mut current: Vec<usize> = Vec::new();
        let mut used = 0.0f64;
        for index in 0..items.len() {
            let outer = bases[index] + margins[index][1] + margins[index][3];
            let extra = if current.is_empty() { 0.0 } else { main_gap };
            if !current.is_empty() && used + extra + outer > content_w {
                lines.push(std::mem::take(&mut current));
                used = 0.0;
            }
            current.push(index);
            used += extra + outer;
        }
        if !current.is_empty() {
            lines.push(current);
        }
        if self.nodes[node].style.wrap.as_deref() == Some("wrap-reverse") {
            lines.reverse();
        }

        let mut heights: Vec<f64> = Vec::with_capacity(lines.len());
        for line in &lines {
            let line_items: Vec<usize> = line.iter().map(|&index| items[index]).collect();
            let (_, line_h) =
                self.row(node, &line_items, 0.0, 0.0, content_w, None, main_gap, false)?;
            heights.push(line_h);
        }

        let mut cross_gap = cross_gap;
        let mut total_h = heights.iter().sum::<f64>() + cross_gap * lines.len().saturating_sub(1) as f64;
        let mut offset_y = 0.0f64;
        if let Some(ch) = content_h {
            let style = self.nodes[node].style.clone();
            if style.align_content.is_none() && ch > total_h && !heights.is_empty() {
                // CSS default align-content: normal behaves as stretch: the
                // extra cross space is shared by the lines.
                let share = (ch - total_h) / heights.len() as f64;
                for height in heights.iter_mut() {
                    *height += share;
                }
                total_h = ch;
            }
            let (offset, extra) = Self::justify(
                style.align_content.as_deref().unwrap_or("start"),
                ch - total_h,
                heights.len(),
            );
            offset_y = offset;
            cross_gap += extra;
        }
        let mut cursor = y + offset_y;
        for (line, line_h) in lines.iter().zip(heights.iter()) {
            let line_items: Vec<usize> = line.iter().map(|&index| items[index]).collect();
            self.row(node, &line_items, x, cursor, content_w, Some(*line_h), main_gap, false)?;
            cursor += line_h + cross_gap;
        }
        Ok((content_w, content_h.unwrap_or(total_h)))
    }

    fn flex_base(&mut self, child: usize, available: f64) -> PyResult<f64> {
        let style = self.nodes[child].style.clone();
        let (_, _, basis) = self.flex(&style);
        let mut base = self.resolve_box_size(style.width, child, available)?;
        if base.is_none()
            && let Some(aspect) = style.aspect
        {
            // A known height and an aspect ratio give the width (CSS).
            if let Some(height) = self.resolve_box_size(style.height, child, available)? {
                base = Some(height * aspect);
            }
        }
        let basis_len = self.len(basis, available);
        if base.is_none() {
            base = basis_len;
        }
        let base = match base {
            Some(b) => b,
            None => self.intrinsic_width(child, available)?,
        };
        Ok(base.max(0.0))
    }

    #[allow(clippy::too_many_arguments)]
    fn column(
        &mut self,
        node: usize,
        items: &[usize],
        x: f64,
        y: f64,
        content_w: f64,
        content_h: Option<f64>,
        main_gap: f64,
    ) -> PyResult<(f64, f64)> {
        let style = self.nodes[node].style.clone();
        let align = Self::align_name(Some(style.align_items.as_deref().unwrap_or("stretch")));
        let styles: Vec<Rc<St>> = items.iter().map(|&c| self.nodes[c].style.clone()).collect();
        let margins: Vec<[f64; 4]> = styles
            .iter()
            .map(|s| self.edges(&s.margin, content_w))
            .collect();
        let mut widths = Vec::with_capacity(items.len());
        let mut aligns = Vec::with_capacity(items.len());
        for (index, &child) in items.iter().enumerate() {
            let cs = &styles[index];
            let [_, margin_r, _, margin_l] = margins[index];
            let child_align = Self::align_name(Some(cs.align_self.as_deref().unwrap_or(&align)));
            let mut width = self.resolve_box_size(cs.width, child, content_w)?;
            if width.is_none() && child_align == "stretch" {
                width = Some((content_w - margin_l - margin_r).max(0.0));
            }
            let width = match width {
                Some(w) => w,
                None => self
                    .intrinsic_width(child, content_w)?
                    .min((content_w - margin_l - margin_r).max(0.0)),
            };
            aligns.push(child_align);
            widths.push(self.clamp(width, cs, content_w, true).max(0.0));
        }
        let mut heights = Vec::with_capacity(items.len());
        for (index, &child) in items.iter().enumerate() {
            heights.push(
                self.place(
                    child,
                    0.0,
                    0.0,
                    Some(widths[index]),
                    None,
                    content_w,
                    content_h.unwrap_or(0.0),
                    false,
                )?
                .1,
            );
        }
        let gaps = main_gap * (items.len().saturating_sub(1)) as f64;
        let vertical_margins: f64 = margins.iter().map(|m| m[0] + m[2]).sum();
        let mut total = heights.iter().sum::<f64>() + vertical_margins + gaps;
        let flexes: Vec<(f64, f64, Len)> = styles.iter().map(|s| self.flex(s)).collect();
        let mut floors: Vec<f64> = Vec::with_capacity(items.len());
        for (index, &child) in items.iter().enumerate() {
            let style = &styles[index];
            let measured = heights[index];
            let floor = if !style.overflow_visible {
                0.0
            } else if let Some(minimum) = self.len(style.min_height, content_h.unwrap_or(0.0)) {
                minimum
            } else if self.is_text_leaf(child) {
                measured
            } else {
                self.min_content_height(child, content_h.unwrap_or(0.0))?
                    .min(measured)
            };
            floors.push(floor);
        }
        let mut finals = heights.clone();
        if let Some(ch) = content_h {
            let free = ch - total;
            if free > 0.0 && flexes.iter().any(|f| f.0 != 0.0) {
                let factors: f64 = flexes.iter().map(|f| f.0).sum();
                finals = heights
                    .iter()
                    .zip(&flexes)
                    .map(|(&v, f)| v + free * f.0 / factors)
                    .collect();
            } else if free < 0.0 && flexes.iter().any(|f| f.1 != 0.0) {
                let weights: Vec<f64> = heights
                    .iter()
                    .zip(&flexes)
                    .map(|(&v, f)| v * if f.1 != 0.0 { f.1 } else { 1.0 })
                    .collect();
                let factors: f64 = weights.iter().sum();
                if factors != 0.0 {
                    finals = heights
                        .iter()
                        .zip(&weights)
                        .zip(&floors)
                        .map(|((&v, &w), &fl)| (v + free * w / factors).max(fl))
                        .collect();
                }
            }
            finals = finals
                .iter()
                .zip(&styles)
                .map(|(&v, s)| self.clamp(v, s, ch, false))
                .collect();
            total = finals.iter().sum::<f64>() + vertical_margins + gaps;
        }
        let autos_y: Vec<(bool, bool)> = styles
            .iter()
            .map(|s| self.auto_margin_sides(s, false))
            .collect();
        let auto_count_y: usize = autos_y.iter().map(|&(a, b)| a as usize + b as usize).sum();
        let free_after = content_h.unwrap_or(total) - total;
        let auto_size_y = if auto_count_y > 0 && free_after > 0.0 {
            free_after / auto_count_y as f64
        } else {
            0.0
        };
        let (offset, extra) = if auto_size_y != 0.0 {
            (0.0, 0.0)
        } else {
            Self::justify(
                style.justify.as_deref().unwrap_or("flex-start"),
                free_after,
                items.len(),
            )
        };
        let mut cursor = y + offset;
        let mut max_right = 0.0f64;
        for (index, &child) in items.iter().enumerate() {
            let [mut margin_t, margin_r, mut margin_b, margin_l] = margins[index];
            let (top_auto, bottom_auto) = autos_y[index];
            if top_auto {
                margin_t += auto_size_y;
            }
            if bottom_auto {
                margin_b += auto_size_y;
            }
            let (left_auto, right_auto) = self.auto_margin_sides(&styles[index], true);
            let w = widths[index];
            let mut alignment = aligns[index].clone();
            if style.direction.as_deref() == Some("rtl") {
                // RTL: the cross-start edge is on the right.
                alignment = match alignment.as_str() {
                    "flex-start" | "start" | "stretch" => "flex-end".to_string(),
                    "flex-end" | "end" => "flex-start".to_string(),
                    other => other.to_string(),
                };
            }
            let child_x = if left_auto && right_auto {
                x + (content_w - w) / 2.0
            } else if left_auto {
                x + content_w - w - margin_r
            } else if right_auto {
                x + margin_l
            } else if alignment == "center" {
                x + margin_l + (content_w - w - margin_l - margin_r) / 2.0
            } else if alignment == "flex-end" {
                x + content_w - w - margin_r
            } else {
                x + margin_l
            };
            let size = if finals[index] == heights[index] {
                self.place_measured(child, child_x, cursor + margin_t, Some(finals[index]))
            } else {
                self.place(
                    child,
                    child_x,
                    cursor + margin_t,
                    Some(w),
                    Some(finals[index]),
                    content_w,
                    content_h.unwrap_or(0.0),
                    false,
                )?
            };
            cursor += margin_t + size.1 + margin_b + main_gap + extra;
            max_right = max_right.max(margin_l + size.0 + margin_r);
        }
        if style.dir == Dir::ColumnReverse {
            let span = content_h.unwrap_or(total);
            for &child in items {
                if let Some(frame) = self.nodes[child].frame {
                    let delta = 2.0 * y + span - 2.0 * frame[1] - frame[3];
                    if delta != 0.0 {
                        self.translate(child, 0.0, delta, true);
                    }
                }
            }
        }
        Ok((max_right, content_h.unwrap_or(total)))
    }

    #[allow(clippy::too_many_arguments)]
    fn row(
        &mut self,
        node: usize,
        items: &[usize],
        x: f64,
        y: f64,
        content_w: f64,
        content_h: Option<f64>,
        main_gap: f64,
        reverse: bool,
    ) -> PyResult<(f64, f64)> {
        let style = self.nodes[node].style.clone();
        let align = if style.block {
            // Block containers stretch their children (the Python rule).
            "stretch".to_string()
        } else {
            Self::align_name(style.align_items.as_deref())
        };
        let styles: Vec<Rc<St>> = items.iter().map(|&c| self.nodes[c].style.clone()).collect();
        let margins: Vec<[f64; 4]> = styles
            .iter()
            .map(|s| self.edges(&s.margin, content_w))
            .collect();
        let mut bases = Vec::with_capacity(items.len());
        for &child in items {
            bases.push(self.flex_base(child, content_w)?);
        }
        let gaps = main_gap * (items.len().saturating_sub(1)) as f64;
        let horizontal_margins: f64 = margins.iter().map(|m| m[1] + m[3]).sum();
        let total = bases.iter().sum::<f64>() + horizontal_margins + gaps;
        let flexes: Vec<(f64, f64, Len)> = styles.iter().map(|s| self.flex(s)).collect();
        let mut widths = bases.clone();
        let free = content_w - total;
        if free > 0.0 && flexes.iter().any(|f| f.0 != 0.0) {
            let factors: f64 = flexes.iter().map(|f| f.0).sum();
            widths = bases
                .iter()
                .zip(&flexes)
                .map(|(&v, f)| v + free * f.0 / factors)
                .collect();
        } else if free < 0.0 && flexes.iter().any(|f| f.1 != 0.0) {
            let weights: Vec<f64> = bases
                .iter()
                .zip(&flexes)
                .map(|(&v, f)| v * if f.1 != 0.0 { f.1 } else { 1.0 })
                .collect();
            let factors: f64 = weights.iter().sum();
            if factors != 0.0 {
                widths = widths
                    .iter()
                    .zip(&weights)
                    .map(|(&v, &w)| v + free * w / factors)
                    .collect();
            }
        }
        for (index, &child) in items.iter().enumerate() {
            widths[index] = widths[index].max(self.automatic_min_width(child, content_w)?);
        }
        for (index, s) in styles.iter().enumerate() {
            widths[index] = self.clamp(widths[index], s, content_w, true);
        }
        let total = widths.iter().sum::<f64>() + horizontal_margins + gaps;
        let autos: Vec<(bool, bool)> = styles
            .iter()
            .map(|s| self.auto_margin_sides(s, true))
            .collect();
        let auto_count: usize = autos.iter().map(|&(a, b)| a as usize + b as usize).sum();
        let free_after = content_w - total;
        let auto_size = if auto_count > 0 && free_after > 0.0 {
            free_after / auto_count as f64
        } else {
            0.0
        };
        let (offset, extra) = if auto_size != 0.0 {
            (0.0, 0.0)
        } else {
            Self::justify(
                style.justify.as_deref().unwrap_or("flex-start"),
                free_after,
                items.len(),
            )
        };
        let mut cursor = x + offset;
        let mut placed = Vec::with_capacity(items.len());
        let mut heights = Vec::with_capacity(items.len());
        for (index, &child) in items.iter().enumerate() {
            let [margin_t, mut margin_r, _, mut margin_l] = margins[index];
            let (left_auto, right_auto) = autos[index];
            if left_auto {
                margin_l += auto_size;
            }
            if right_auto {
                margin_r += auto_size;
            }
            let size = self.place(
                child,
                cursor + margin_l,
                y + margin_t,
                Some(widths[index]),
                None,
                content_w,
                content_h.unwrap_or(0.0),
                false,
            )?;
            heights.push(size.1);
            // Python keeps (marginT, marginR) here and reads them as top/bottom.
            placed.push((child, cursor + margin_l, widths[index], margin_t, margin_r));
            cursor += margin_l + widths[index] + margin_r + main_gap + extra;
        }
        let max_h = if heights.is_empty() {
            0.0
        } else {
            heights.iter().cloned().fold(f64::NEG_INFINITY, f64::max)
        };
        // The line's cross size: the definite container height when there is
        // one (CSS aligns within the line, not within the tallest item).
        let line_h = content_h.unwrap_or(max_h);
        for (index, &(child, child_x, child_w, margin_t, margin_b)) in placed.iter().enumerate() {
            let height = heights[index];
            let child_align = styles[index]
                .align_self
                .clone()
                .unwrap_or_else(|| align.clone());
            // CSS stretches only an auto cross size: an explicit height wins.
            let auto_height = self
                .resolve_box_size(styles[index].height, child, content_h.unwrap_or(0.0))?
                .is_none();
            if child_align == "stretch" && content_h.is_some() && auto_height {
                let ch = content_h.unwrap_or(0.0);
                let final_h = (ch - margin_t - margin_b).max(0.0);
                if final_h == height {
                    self.place_measured(child, child_x, y + margin_t, Some(final_h));
                } else {
                    self.place(
                        child,
                        child_x,
                        y + margin_t,
                        Some(child_w),
                        Some(final_h),
                        content_w,
                        ch,
                        false,
                    )?;
                }
            } else if child_align == "center" {
                self.place_measured(
                    child,
                    child_x,
                    y + margin_t + (line_h - height) / 2.0,
                    Some(height),
                );
            } else if child_align == "flex-end" {
                self.place_measured(
                    child,
                    child_x,
                    y + margin_t + (line_h - height),
                    Some(height),
                );
            }
        }
        if reverse
            || style.dir == Dir::RowReverse
            || style.direction.as_deref() == Some("rtl")
        {
            for &child in items {
                if let Some(frame) = self.nodes[child].frame {
                    let delta = 2.0 * x + content_w - 2.0 * frame[0] - frame[2];
                    if delta != 0.0 {
                        self.translate(child, delta, 0.0, true);
                    }
                }
            }
        }
        Ok((content_w, content_h.unwrap_or(max_h)))
    }
}

/// Column track sizes; `Unsupported` for templates the port does not cover.
fn grid_tracks(template: &str, available: f64, gap: f64) -> Load<Vec<f64>> {
    let mut specs: Vec<(bool, f64)> = Vec::new(); // (is_fraction, value)
    for token in template.split_whitespace() {
        let lower = token.trim().to_lowercase();
        if let Some(rest) = lower.strip_suffix("fr") {
            specs.push((true, rest.parse::<f64>().map_err(|_| Unsupported)?));
        } else if let Some(rest) = lower.strip_suffix('%') {
            let value = rest.parse::<f64>().map_err(|_| Unsupported)?;
            specs.push((false, available * value / 100.0));
        } else if let Some(rest) = lower.strip_suffix("px") {
            specs.push((false, rest.parse::<f64>().map_err(|_| Unsupported)?));
        } else if let Ok(value) = lower.parse::<f64>() {
            specs.push((false, value));
        } else {
            return Err(Unsupported);
        }
    }
    if specs.is_empty() {
        return Ok(vec![available]);
    }
    let fixed: f64 = specs.iter().filter(|spec| !spec.0).map(|spec| spec.1).sum();
    let fractions: f64 = specs.iter().filter(|spec| spec.0).map(|spec| spec.1).sum();
    let remaining = (available - fixed - gap * (specs.len() as f64 - 1.0)).max(0.0);
    Ok(specs
        .iter()
        .map(|&(is_fraction, value)| {
            if !is_fraction {
                value
            } else if fractions > 0.0 {
                remaining * value / fractions
            } else {
                0.0
            }
        })
        .collect())
}

fn context<'py>(ctx: &Bound<'py, PyTuple>) -> PyResult<Context<'py>> {
    if ctx.len() != 8 {
        return Err(PyValueError::new_err(
            "context must be (Frame, Size, Constraints, Percent, AUTO, MIN_CONTENT, MAX_CONTENT, FIT_CONTENT)",
        ));
    }
    Ok(Context {
        frame: ctx.get_item(0)?,
        size: ctx.get_item(1)?,
        constraints: ctx.get_item(2)?,
        percent: ctx.get_item(3)?,
        auto: ctx.get_item(4)?,
        min_content: ctx.get_item(5)?,
        max_content: ctx.get_item(6)?,
        fit_content: ctx.get_item(7)?,
    })
}

fn engine<'py>(
    py: Python<'py>,
    root: &Bound<'py, PyAny>,
    measure: &Bound<'py, PyAny>,
    ctx: &Bound<'py, PyTuple>,
    reuse_clean: bool,
    viewport: (f64, f64),
) -> PyResult<Option<Engine<'py>>> {
    let mut engine = Engine {
        py,
        ctx: context(ctx)?,
        measure: measure.clone(),
        nodes: Vec::new(),
        reuse_clean,
        viewport,
        intrinsic: HashMap::new(),
        min_content: HashMap::new(),
        min_content_height_cache: HashMap::new(),
    };
    let mut styles = HashMap::new();
    if engine.load(root, &mut styles).is_err() {
        record_fallback();
        return Ok(None);
    }
    NATIVE_CALLS.fetch_add(1, Ordering::Relaxed);
    Ok(Some(engine))
}

/// Lay out *root* in *width* x *height*, like ``ruo.layout.layout``.
/// Returns False, touching nothing, when the tree needs the Python engine.
#[pyfunction]
fn layout(
    py: Python<'_>,
    root: &Bound<'_, PyAny>,
    width: f64,
    height: f64,
    measure: &Bound<'_, PyAny>,
    ctx: &Bound<'_, PyTuple>,
) -> PyResult<bool> {
    let Some(mut engine) = engine(py, root, measure, ctx, false, (width, height))? else {
        return Ok(false);
    };
    engine.place(0, 0.0, 0.0, None, None, width, height, true)?;
    engine.write_back()?;
    Ok(true)
}

/// ``ruo.layout.layoutSubtree`` for a box laid out before, or None.
#[pyfunction]
#[pyo3(signature = (root, measure, ctx, natural=false, reuse_clean=false, viewport=None))]
#[allow(clippy::too_many_arguments)]
fn layout_subtree(
    py: Python<'_>,
    root: &Bound<'_, PyAny>,
    measure: &Bound<'_, PyAny>,
    ctx: &Bound<'_, PyTuple>,
    natural: bool,
    reuse_clean: bool,
    viewport: Option<(f64, f64)>,
) -> PyResult<Option<(f64, f64)>> {
    let Some(mut engine) = engine(
        py,
        root,
        measure,
        ctx,
        reuse_clean,
        viewport.unwrap_or((0.0, 0.0)),
    )?
    else {
        return Ok(None);
    };
    let Some(c) = engine.nodes[0].constraints else {
        return Err(PyValueError::new_err("box has never been laid out"));
    };
    let (x, y) = engine.nodes[0].origin;
    let (forced_w, forced_h) = if natural {
        (None, None)
    } else {
        (c.forced_w, c.forced_h)
    };
    let size = engine.place(0, x, y, forced_w, forced_h, c.avail_w, c.avail_h, c.stretch)?;
    engine.write_back()?;
    Ok(Some(size))
}

/// Python classes and helpers the instance walk needs, in this order:
/// (ComponentInstance, TextInstance, HostInstance, Style, emptyStyle(),
///  textStyle(parent), fitContentStyle(style)).
struct Walk<'py> {
    component: Bound<'py, PyAny>,
    text: Bound<'py, PyAny>,
    host: Bound<'py, PyAny>,
    style_class: Bound<'py, PyAny>,
    empty_style: Bound<'py, PyAny>,
    text_style: Bound<'py, PyAny>,
    fit_content: Bound<'py, PyAny>,
}

impl<'py> Engine<'py> {
    fn push_node(
        &mut self,
        object: Bound<'py, PyAny>,
        style_object: Bound<'py, PyAny>,
        text: Option<Bound<'py, PyAny>>,
        children: Vec<usize>,
    ) -> Load<usize> {
        let style = cached_style(&self.ctx, &style_object)?;
        // Inline formatting context (a block container whose children are
        // all inline-level): not ported - fall back to the Python engine.
        if style.block
            && !children.is_empty()
            && children.iter().all(|&child| {
                self.nodes[child].text.is_some() && self.nodes[child].children.is_empty()
            })
        {
            return Err(miss("inline flow"));
        }
        self.nodes.push(Node {
            object,
            style_object,
            style,
            text,
            children,
            fresh: true,
            frame: None,
            origin: (0.0, 0.0),
            constraints: None,
            last_size: None,
            loaded_frame: None,
            loaded_origin: (0.0, 0.0),
            loaded_constraints: None,
            loaded_size: None,
        });
        Ok(self.nodes.len() - 1)
    }

    /// ``runtime._collect`` without building ``Box`` objects.
    fn walk(
        &mut self,
        walk: &Walk<'py>,
        item: &Bound<'py, PyAny>,
        parent_style: &Bound<'py, PyAny>,
        out: &mut Vec<usize>,
    ) -> Load<()> {
        let py = self.py;
        let get = |name: &Bound<'py, PyString>| item.getattr(name).map_err(|_| Unsupported);
        let class = item.get_type();
        if class.is(&walk.component) {
            let mounted: Vec<Bound<'py, PyAny>> = get(intern!(py, "mounted"))?
                .extract()
                .map_err(|_| Unsupported)?;
            for child in &mounted {
                self.walk(walk, child, parent_style, out)?;
            }
            return Ok(());
        }
        if class.is(&walk.text) {
            let style = walk
                .text_style
                .call1((parent_style,))
                .map_err(|_| Unsupported)?;
            let node = get(intern!(py, "node"))?;
            let text = get(intern!(py, "text"))?;
            out.push(self.push_node(node, style, Some(text), Vec::new())?);
            return Ok(());
        }
        if !class.is(&walk.host) {
            return Err(Unsupported);
        }
        let kind: String = get(intern!(py, "kind"))?
            .extract()
            .map_err(|_| Unsupported)?;
        if kind == "Image" {
            return Err(Unsupported);
        }
        let props = get(intern!(py, "props"))?;
        let raw = props
            .call_method1(intern!(py, "get"), (intern!(py, "style"),))
            .map_err(|_| Unsupported)?;
        let mut style = if raw
            .is_instance(&walk.style_class)
            .map_err(|_| Unsupported)?
        {
            raw
        } else {
            walk.empty_style.clone()
        };
        if matches!(kind.as_str(), "Text" | "Button" | "Link")
            && style
                .getattr(intern!(py, "width"))
                .map_err(|_| Unsupported)?
                .is_none()
        {
            style = walk.fit_content.call1((&style,)).map_err(|_| Unsupported)?;
        }
        let mounted: Vec<Bound<'py, PyAny>> = get(intern!(py, "mounted"))?
            .extract()
            .map_err(|_| Unsupported)?;
        let mut text = None;
        let mut children = Vec::new();
        let all_text = mounted.iter().all(|child| child.get_type().is(&walk.text));
        if kind == "Text" && all_text {
            let mut joined = String::new();
            for child in &mounted {
                let part: String = child
                    .getattr(intern!(py, "text"))
                    .and_then(|t| t.extract())
                    .map_err(|_| Unsupported)?;
                joined.push_str(&part);
            }
            text = Some(PyString::new(py, &joined).into_any());
        } else {
            for child in &mounted {
                self.walk(walk, child, &style, &mut children)?;
            }
            if kind == "Input" {
                let pick = |name: &Bound<'py, PyString>| -> Load<Option<Bound<'py, PyAny>>> {
                    let value = props
                        .call_method1(intern!(py, "get"), (name,))
                        .map_err(|_| Unsupported)?;
                    Ok(value.is_truthy().map_err(|_| Unsupported)?.then_some(value))
                };
                let value = match pick(intern!(py, "value"))? {
                    Some(v) => Some(v),
                    None => pick(intern!(py, "placeholder"))?,
                };
                let shown = match value {
                    Some(v) => v.str().map_err(|_| Unsupported)?.into_any(),
                    None => PyString::new(py, "").into_any(),
                };
                text = Some(shown);
            }
        }
        let node = get(intern!(py, "node"))?;
        out.push(self.push_node(node, style, text, children)?);
        Ok(())
    }
}

/// Changed host frames, the new sent map and the content size.
type LaidOut<'py> = (Bound<'py, PyList>, Bound<'py, PyDict>, f64, f64);

/// Lay out a mounted instance tree in one call: walk the instances like
/// ``runtime._collect``, lay out under a synthetic root, then report only the
/// host frames that changed since *sent* (``{id(node): (node, frame)}``).
/// Returns ``(changed [(node, frame)], new sent, content width, content
/// height)``, or None when the tree needs the Python path.
#[pyfunction]
#[allow(clippy::too_many_arguments)]
fn layout_instances<'py>(
    py: Python<'py>,
    instance: &Bound<'py, PyAny>,
    root_style: &Bound<'py, PyAny>,
    adjust_top: &Bound<'py, PyAny>,
    width: f64,
    height: f64,
    measure: &Bound<'py, PyAny>,
    ctx: &Bound<'py, PyTuple>,
    helpers: &Bound<'py, PyTuple>,
    sent: &Bound<'py, PyDict>,
) -> PyResult<Option<LaidOut<'py>>> {
    if helpers.len() != 7 {
        return Err(PyValueError::new_err("helpers must have 7 items"));
    }
    let walk = Walk {
        component: helpers.get_item(0)?,
        text: helpers.get_item(1)?,
        host: helpers.get_item(2)?,
        style_class: helpers.get_item(3)?,
        empty_style: helpers.get_item(4)?,
        text_style: helpers.get_item(5)?,
        fit_content: helpers.get_item(6)?,
    };
    let mut engine = Engine {
        py,
        ctx: context(ctx)?,
        measure: measure.clone(),
        nodes: Vec::new(),
        reuse_clean: false,
        viewport: (width, height),
        intrinsic: HashMap::new(),
        min_content: HashMap::new(),
        min_content_height_cache: HashMap::new(),
    };
    let mut tops = Vec::new();
    let none = py.None().into_bound(py);
    let loaded = (|| -> Load<usize> {
        engine.walk(&walk, instance, &none, &mut tops)?;
        if tops.len() == 1 {
            let top = tops[0];
            let adjusted = adjust_top
                .call1((&engine.nodes[top].style_object,))
                .map_err(|_| Unsupported)?;
            engine.nodes[top].style = cached_style(&engine.ctx, &adjusted)?;
            engine.nodes[top].style_object = adjusted;
        }
        {
            // The synthetic root's style depends on the adjusted top style.
            let top_style = if tops.len() == 1 {
                engine.nodes[tops[0]].style_object.clone()
            } else {
                none.clone()
            };
            let style = root_style.call1((top_style,)).map_err(|_| Unsupported)?;
            engine.push_node(none.clone(), style, None, tops.clone())
        }
    })();
    let Ok(root) = loaded else {
        record_fallback();
        return Ok(None);
    };
    NATIVE_CALLS.fetch_add(1, Ordering::Relaxed);
    engine.place(root, 0.0, 0.0, None, None, width, height, true)?;

    let changed = PyList::empty(py);
    let next = PyDict::new(py);
    let (mut content_w, mut content_h) = (0.0f64, 0.0f64);
    for node in &engine.nodes {
        let Some([x, y, w, h]) = node.frame else {
            continue;
        };
        content_w = content_w.max(x + w);
        content_h = content_h.max(y + h);
        if node.object.is_none() {
            continue;
        }
        let key = node.object.as_ptr() as usize;
        let previous = sent.get_item(key)?;
        let unchanged = match &previous {
            Some(entry) => {
                let entry = entry.cast::<PyTuple>()?;
                let same_node = entry.get_item(0)?.is(&node.object);
                let frame = entry.get_item(1)?;
                let values: (f64, f64, f64, f64) = (
                    frame.getattr(intern!(py, "x"))?.extract()?,
                    frame.getattr(intern!(py, "y"))?.extract()?,
                    frame.getattr(intern!(py, "width"))?.extract()?,
                    frame.getattr(intern!(py, "height"))?.extract()?,
                );
                same_node && values == (x, y, w, h)
            }
            None => false,
        };
        if unchanged {
            next.set_item(key, previous)?;
        } else {
            let frame = engine.ctx.frame.call1((x, y, w, h))?;
            changed.append((&node.object, &frame))?;
            next.set_item(key, (&node.object, frame))?;
        }
    }
    Ok(Some((changed, next, content_w, content_h)))
}

/// (native calls, fallbacks to Python) since the module was loaded.
#[pyfunction]
fn stats() -> (u64, u64) {
    (
        NATIVE_CALLS.load(Ordering::Relaxed),
        FALLBACKS.load(Ordering::Relaxed),
    )
}

/// Fallbacks to Python per reason (style field or value) since load.
#[pyfunction]
fn fallback_reasons() -> HashMap<&'static str, u64> {
    MISS_COUNTS.with(|m| m.borrow().clone())
}

#[pymodule]
fn _native(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_function(wrap_pyfunction!(layout, m)?)?;
    m.add_function(wrap_pyfunction!(layout_subtree, m)?)?;
    m.add_function(wrap_pyfunction!(layout_instances, m)?)?;
    m.add_function(wrap_pyfunction!(stats, m)?)?;
    m.add_function(wrap_pyfunction!(fallback_reasons, m)?)?;
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn len_or_prefers_the_specific_value() {
        assert_eq!(Len::None.or(Len::Px(4.0)), Len::Px(4.0));
        assert_eq!(Len::Pct(50.0).or(Len::Px(4.0)), Len::Pct(50.0));
        assert_eq!(Len::None.or(Len::None), Len::None);
    }

    #[test]
    fn align_name_normalizes_the_css_keywords() {
        assert_eq!(Engine::align_name(None), "stretch");
        assert_eq!(Engine::align_name(Some("start")), "flex-start");
        assert_eq!(Engine::align_name(Some("self-start")), "flex-start");
        assert_eq!(Engine::align_name(Some("end")), "flex-end");
        assert_eq!(Engine::align_name(Some("self-end")), "flex-end");
        assert_eq!(Engine::align_name(Some("normal")), "stretch");
        assert_eq!(Engine::align_name(Some(" Center ")), "center");
    }

    #[test]
    fn justify_returns_offset_and_spacing() {
        // No free space, or no items: no offset and no extra gap.
        assert_eq!(Engine::justify("center", 0.0, 2), (0.0, 0.0));
        assert_eq!(Engine::justify("center", -10.0, 2), (0.0, 0.0));
        assert_eq!(Engine::justify("center", 10.0, 0), (0.0, 0.0));
        // Single-item distribution modes have nothing to distribute.
        assert_eq!(Engine::justify("space-between", 10.0, 1), (0.0, 0.0));
        // Regular modes.
        assert_eq!(Engine::justify("center", 10.0, 2), (5.0, 0.0));
        assert_eq!(Engine::justify("flex-end", 10.0, 2), (10.0, 0.0));
        assert_eq!(Engine::justify("end", 10.0, 2), (10.0, 0.0));
        assert_eq!(Engine::justify("right", 10.0, 2), (10.0, 0.0));
        assert_eq!(Engine::justify("space-between", 10.0, 3), (0.0, 5.0));
        assert_eq!(Engine::justify("space-around", 12.0, 2), (3.0, 6.0));
        assert_eq!(Engine::justify("space-evenly", 12.0, 2), (4.0, 4.0));
        // Unknown modes fall back to flex-start.
        assert_eq!(Engine::justify("mystery", 10.0, 2), (0.0, 0.0));
        assert_eq!(Engine::justify("flex-start", 10.0, 2), (0.0, 0.0));
    }
}
