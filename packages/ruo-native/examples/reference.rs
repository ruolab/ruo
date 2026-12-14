//! Pure-Rust reference for `scripts/bench_runtime.py`: the same 1000-row tree,
//! rebuilt from a description each update, diffed against the previous one and
//! laid out with Taffy. `cargo run --release --example reference`.

use std::time::Instant;

use taffy::prelude::*;

#[derive(Clone, PartialEq)]
struct Row {
    text: String,
}

fn describe(tick: usize, rows: usize) -> Vec<Row> {
    (0..rows)
        .map(|i| Row {
            text: format!("row {i} / {tick}"),
        })
        .collect()
}

fn main() {
    let rows = 1000;
    let mut tree: TaffyTree<String> = TaffyTree::new();
    let column = tree
        .new_leaf(Style {
            flex_direction: FlexDirection::Column,
            size: Size {
                width: length(800.0_f32),
                height: auto(),
            },
            ..Default::default()
        })
        .unwrap();
    let mut texts = Vec::with_capacity(rows);
    let mut previous = describe(0, rows);
    for row in &previous {
        let text = tree
            .new_leaf_with_context(Style::default(), row.text.clone())
            .unwrap();
        let square = tree
            .new_leaf(Style {
                size: Size {
                    width: length(10.0_f32),
                    height: length(10.0_f32),
                },
                ..Default::default()
            })
            .unwrap();
        let line = tree
            .new_with_children(
                Style {
                    flex_direction: FlexDirection::Row,
                    gap: Size {
                        width: length(4.0_f32),
                        height: length(4.0_f32),
                    },
                    padding: Rect {
                        left: length(2.0_f32),
                        right: length(2.0_f32),
                        top: length(2.0_f32),
                        bottom: length(2.0_f32),
                    },
                    ..Default::default()
                },
                &[text, square],
            )
            .unwrap();
        tree.add_child(column, line).unwrap();
        texts.push(text);
    }
    // Fixed-size glyphs, like the headless backend's text measure.
    let measure = |_: Size<Option<f32>>,
                   _: Size<AvailableSpace>,
                   _: NodeId,
                   text: Option<&mut String>,
                   _: &Style| {
        let chars = text.map_or(0, |t| t.chars().count()) as f32;
        Size {
            width: chars * 7.0,
            height: 14.0,
        }
    };
    let available = Size {
        width: AvailableSpace::Definite(800.0),
        height: AvailableSpace::Definite(600.0),
    };
    tree.compute_layout_with_measure(column, available, measure)
        .unwrap();
    let updates = 50;
    let start = Instant::now();
    for tick in 1..=updates {
        let next = describe(tick, rows);
        for (index, (old, new)) in previous.iter().zip(&next).enumerate() {
            if old != new {
                *tree.get_node_context_mut(texts[index]).unwrap() = new.text.clone();
                tree.mark_dirty(texts[index]).unwrap();
            }
        }
        tree.compute_layout_with_measure(column, available, measure)
            .unwrap();
        previous = next;
    }
    let per = start.elapsed().as_secs_f64() * 1000.0 / updates as f64;
    println!("rust reference: rows={rows} update={per:.2}ms");
}
