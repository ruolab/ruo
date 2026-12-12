from __future__ import annotations

from typing import Any

from ruo import Element
from ruo.svg import Svg, SvgCircle, SvgLine, SvgPath

__all__ = ["GitBranch", "GitBranchMinus", "GitBranchPlus", "GitCommit", "GitCommitHorizontal", "GitCommitVertical", "GitCompare", "GitCompareArrows", "GitFork", "GitGraph", "GitMerge", "GitMergeConflict", "GitPullRequest", "GitPullRequestArrow", "GitPullRequestClosed", "GitPullRequestCreate", "GitPullRequestCreateArrow", "GitPullRequestDraft"]


def GitBranch(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant == "solid":
        return (
            <Svg
                width={size}
                height={size}
                viewBox="0 0 24 24"
                fill={color or "currentColor"}
                stroke={color or "currentColor"}
                strokeWidth={1}
                strokeLinecap="round"
                strokeLinejoin="round"
                className={className}
                extraProps={props}
                style={{"cornerShape": "squircle"}}
            >
                <SvgPath d="M15 6a9 9 0 0 0-9 9V3" />
                <SvgCircle cx={18} cy={6} r={3} />
                <SvgCircle cx={6} cy={18} r={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GitBranch has no {variant!r} variant; available: outline, solid, mini, micro"
        )
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
            className={className}
            extraProps={props}
            style={{"cornerShape": "squircle"}}
        >
                <SvgPath d="M15 6a9 9 0 0 0-9 9V3" />
                <SvgCircle cx={18} cy={6} r={3} />
                <SvgCircle cx={6} cy={18} r={3} />
    </Svg>
    )


def GitBranchMinus(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant == "solid":
        return (
            <Svg
                width={size}
                height={size}
                viewBox="0 0 24 24"
                fill={color or "currentColor"}
                stroke={color or "currentColor"}
                strokeWidth={1}
                strokeLinecap="round"
                strokeLinejoin="round"
                className={className}
                extraProps={props}
                style={{"cornerShape": "squircle"}}
            >
                <SvgPath d="M15 6a9 9 0 0 0-9 9V3" />
                <SvgPath d="M21 18h-6" />
                <SvgCircle cx={18} cy={6} r={3} />
                <SvgCircle cx={6} cy={18} r={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GitBranchMinus has no {variant!r} variant; available: outline, solid, mini, micro"
        )
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
            className={className}
            extraProps={props}
            style={{"cornerShape": "squircle"}}
        >
                <SvgPath d="M15 6a9 9 0 0 0-9 9V3" />
                <SvgPath d="M21 18h-6" />
                <SvgCircle cx={18} cy={6} r={3} />
                <SvgCircle cx={6} cy={18} r={3} />
    </Svg>
    )


def GitBranchPlus(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant == "solid":
        return (
            <Svg
                width={size}
                height={size}
                viewBox="0 0 24 24"
                fill={color or "currentColor"}
                stroke={color or "currentColor"}
                strokeWidth={1}
                strokeLinecap="round"
                strokeLinejoin="round"
                className={className}
                extraProps={props}
                style={{"cornerShape": "squircle"}}
            >
                <SvgPath d="M6 3v12" />
                <SvgPath d="M18 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6" />
                <SvgPath d="M6 21a3 3 0 1 0 0-6 3 3 0 0 0 0 6" />
                <SvgPath d="M15 6a9 9 0 0 0-9 9" />
                <SvgPath d="M18 15v6" />
                <SvgPath d="M21 18h-6" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GitBranchPlus has no {variant!r} variant; available: outline, solid, mini, micro"
        )
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
            className={className}
            extraProps={props}
            style={{"cornerShape": "squircle"}}
        >
                <SvgPath d="M6 3v12" />
                <SvgPath d="M18 9a3 3 0 1 0 0-6 3 3 0 0 0 0 6" />
                <SvgPath d="M6 21a3 3 0 1 0 0-6 3 3 0 0 0 0 6" />
                <SvgPath d="M15 6a9 9 0 0 0-9 9" />
                <SvgPath d="M18 15v6" />
                <SvgPath d="M21 18h-6" />
    </Svg>
    )


def GitCommit(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant == "solid":
        return (
            <Svg
                width={size}
                height={size}
                viewBox="0 0 24 24"
                fill={color or "currentColor"}
                stroke={color or "currentColor"}
                strokeWidth={1}
                strokeLinecap="round"
                strokeLinejoin="round"
                className={className}
                extraProps={props}
                style={{"cornerShape": "squircle"}}
            >
                <SvgCircle cx={12} cy={12} r={3} />
                <SvgLine x1={3} x2={9} y1={12} y2={12} />
                <SvgLine x1={15} x2={21} y1={12} y2={12} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GitCommit has no {variant!r} variant; available: outline, solid, mini, micro"
        )
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
            className={className}
            extraProps={props}
            style={{"cornerShape": "squircle"}}
        >
                <SvgCircle cx={12} cy={12} r={3} />
                <SvgLine x1={3} x2={9} y1={12} y2={12} />
                <SvgLine x1={15} x2={21} y1={12} y2={12} />
    </Svg>
    )


def GitCommitHorizontal(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant == "solid":
        return (
            <Svg
                width={size}
                height={size}
                viewBox="0 0 24 24"
                fill={color or "currentColor"}
                stroke={color or "currentColor"}
                strokeWidth={1}
                strokeLinecap="round"
                strokeLinejoin="round"
                className={className}
                extraProps={props}
                style={{"cornerShape": "squircle"}}
            >
                <SvgCircle cx={12} cy={12} r={3} />
                <SvgLine x1={3} x2={9} y1={12} y2={12} />
                <SvgLine x1={15} x2={21} y1={12} y2={12} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GitCommitHorizontal has no {variant!r} variant; available: outline, solid, mini, micro"
        )
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
            className={className}
            extraProps={props}
            style={{"cornerShape": "squircle"}}
        >
                <SvgCircle cx={12} cy={12} r={3} />
                <SvgLine x1={3} x2={9} y1={12} y2={12} />
                <SvgLine x1={15} x2={21} y1={12} y2={12} />
    </Svg>
    )


def GitCommitVertical(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant == "solid":
        return (
            <Svg
                width={size}
                height={size}
                viewBox="0 0 24 24"
                fill={color or "currentColor"}
                stroke={color or "currentColor"}
                strokeWidth={1}
                strokeLinecap="round"
                strokeLinejoin="round"
                className={className}
                extraProps={props}
                style={{"cornerShape": "squircle"}}
            >
                <SvgPath d="M12 3v6" />
                <SvgCircle cx={12} cy={12} r={3} />
                <SvgPath d="M12 15v6" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GitCommitVertical has no {variant!r} variant; available: outline, solid, mini, micro"
        )
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
            className={className}
            extraProps={props}
            style={{"cornerShape": "squircle"}}
        >
                <SvgPath d="M12 3v6" />
                <SvgCircle cx={12} cy={12} r={3} />
                <SvgPath d="M12 15v6" />
    </Svg>
    )


def GitCompare(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant == "solid":
        return (
            <Svg
                width={size}
                height={size}
                viewBox="0 0 24 24"
                fill={color or "currentColor"}
                stroke={color or "currentColor"}
                strokeWidth={1}
                strokeLinecap="round"
                strokeLinejoin="round"
                className={className}
                extraProps={props}
                style={{"cornerShape": "squircle"}}
            >
                <SvgCircle cx={18} cy={18} r={3} />
                <SvgCircle cx={6} cy={6} r={3} />
                <SvgPath d="M13 6h3a2 2 0 0 1 2 2v7" />
                <SvgPath d="M11 18H8a2 2 0 0 1-2-2V9" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GitCompare has no {variant!r} variant; available: outline, solid, mini, micro"
        )
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
            className={className}
            extraProps={props}
            style={{"cornerShape": "squircle"}}
        >
                <SvgCircle cx={18} cy={18} r={3} />
                <SvgCircle cx={6} cy={6} r={3} />
                <SvgPath d="M13 6h3a2 2 0 0 1 2 2v7" />
                <SvgPath d="M11 18H8a2 2 0 0 1-2-2V9" />
    </Svg>
    )


def GitCompareArrows(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant == "solid":
        return (
            <Svg
                width={size}
                height={size}
                viewBox="0 0 24 24"
                fill={color or "currentColor"}
                stroke={color or "currentColor"}
                strokeWidth={1}
                strokeLinecap="round"
                strokeLinejoin="round"
                className={className}
                extraProps={props}
                style={{"cornerShape": "squircle"}}
            >
                <SvgCircle cx={5} cy={6} r={3} />
                <SvgPath d="M12 6h5a2 2 0 0 1 2 2v7" />
                <SvgPath d="m15 9-3-3 3-3" />
                <SvgCircle cx={19} cy={18} r={3} />
                <SvgPath d="M12 18H7a2 2 0 0 1-2-2V9" />
                <SvgPath d="m9 15 3 3-3 3" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GitCompareArrows has no {variant!r} variant; available: outline, solid, mini, micro"
        )
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
            className={className}
            extraProps={props}
            style={{"cornerShape": "squircle"}}
        >
                <SvgCircle cx={5} cy={6} r={3} />
                <SvgPath d="M12 6h5a2 2 0 0 1 2 2v7" />
                <SvgPath d="m15 9-3-3 3-3" />
                <SvgCircle cx={19} cy={18} r={3} />
                <SvgPath d="M12 18H7a2 2 0 0 1-2-2V9" />
                <SvgPath d="m9 15 3 3-3 3" />
    </Svg>
    )


def GitFork(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant == "solid":
        return (
            <Svg
                width={size}
                height={size}
                viewBox="0 0 24 24"
                fill={color or "currentColor"}
                stroke={color or "currentColor"}
                strokeWidth={1}
                strokeLinecap="round"
                strokeLinejoin="round"
                className={className}
                extraProps={props}
                style={{"cornerShape": "squircle"}}
            >
                <SvgCircle cx={12} cy={18} r={3} />
                <SvgCircle cx={6} cy={6} r={3} />
                <SvgCircle cx={18} cy={6} r={3} />
                <SvgPath d="M18 9v2c0 .6-.4 1-1 1H7c-.6 0-1-.4-1-1V9" />
                <SvgPath d="M12 12v3" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GitFork has no {variant!r} variant; available: outline, solid, mini, micro"
        )
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
            className={className}
            extraProps={props}
            style={{"cornerShape": "squircle"}}
        >
                <SvgCircle cx={12} cy={18} r={3} />
                <SvgCircle cx={6} cy={6} r={3} />
                <SvgCircle cx={18} cy={6} r={3} />
                <SvgPath d="M18 9v2c0 .6-.4 1-1 1H7c-.6 0-1-.4-1-1V9" />
                <SvgPath d="M12 12v3" />
    </Svg>
    )


def GitGraph(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant == "solid":
        return (
            <Svg
                width={size}
                height={size}
                viewBox="0 0 24 24"
                fill={color or "currentColor"}
                stroke={color or "currentColor"}
                strokeWidth={1}
                strokeLinecap="round"
                strokeLinejoin="round"
                className={className}
                extraProps={props}
                style={{"cornerShape": "squircle"}}
            >
                <SvgCircle cx={5} cy={6} r={3} />
                <SvgPath d="M5 9v6" />
                <SvgCircle cx={5} cy={18} r={3} />
                <SvgPath d="M12 3v18" />
                <SvgCircle cx={19} cy={6} r={3} />
                <SvgPath d="M16 15.7A9 9 0 0 0 19 9" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GitGraph has no {variant!r} variant; available: outline, solid, mini, micro"
        )
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
            className={className}
            extraProps={props}
            style={{"cornerShape": "squircle"}}
        >
                <SvgCircle cx={5} cy={6} r={3} />
                <SvgPath d="M5 9v6" />
                <SvgCircle cx={5} cy={18} r={3} />
                <SvgPath d="M12 3v18" />
                <SvgCircle cx={19} cy={6} r={3} />
                <SvgPath d="M16 15.7A9 9 0 0 0 19 9" />
    </Svg>
    )


def GitMerge(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant == "solid":
        return (
            <Svg
                width={size}
                height={size}
                viewBox="0 0 24 24"
                fill={color or "currentColor"}
                stroke={color or "currentColor"}
                strokeWidth={1}
                strokeLinecap="round"
                strokeLinejoin="round"
                className={className}
                extraProps={props}
                style={{"cornerShape": "squircle"}}
            >
                <SvgCircle cx={18} cy={18} r={3} />
                <SvgCircle cx={6} cy={6} r={3} />
                <SvgPath d="M6 21V9a9 9 0 0 0 9 9" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GitMerge has no {variant!r} variant; available: outline, solid, mini, micro"
        )
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
            className={className}
            extraProps={props}
            style={{"cornerShape": "squircle"}}
        >
                <SvgCircle cx={18} cy={18} r={3} />
                <SvgCircle cx={6} cy={6} r={3} />
                <SvgPath d="M6 21V9a9 9 0 0 0 9 9" />
    </Svg>
    )


def GitMergeConflict(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant == "solid":
        return (
            <Svg
                width={size}
                height={size}
                viewBox="0 0 24 24"
                fill={color or "currentColor"}
                stroke={color or "currentColor"}
                strokeWidth={1}
                strokeLinecap="round"
                strokeLinejoin="round"
                className={className}
                extraProps={props}
                style={{"cornerShape": "squircle"}}
            >
                <SvgPath d="M12 6h4a2 2 0 0 1 2 2v7" />
                <SvgPath d="M6 12v9" />
                <SvgPath d="m8.5 3.5-5 5" />
                <SvgPath d="m8.5 8.5-5-5" />
                <SvgCircle cx={18} cy={18} r={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GitMergeConflict has no {variant!r} variant; available: outline, solid, mini, micro"
        )
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
            className={className}
            extraProps={props}
            style={{"cornerShape": "squircle"}}
        >
                <SvgPath d="M12 6h4a2 2 0 0 1 2 2v7" />
                <SvgPath d="M6 12v9" />
                <SvgPath d="m8.5 3.5-5 5" />
                <SvgPath d="m8.5 8.5-5-5" />
                <SvgCircle cx={18} cy={18} r={3} />
    </Svg>
    )


def GitPullRequest(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant == "solid":
        return (
            <Svg
                width={size}
                height={size}
                viewBox="0 0 24 24"
                fill={color or "currentColor"}
                stroke={color or "currentColor"}
                strokeWidth={1}
                strokeLinecap="round"
                strokeLinejoin="round"
                className={className}
                extraProps={props}
                style={{"cornerShape": "squircle"}}
            >
                <SvgCircle cx={18} cy={18} r={3} />
                <SvgCircle cx={6} cy={6} r={3} />
                <SvgPath d="M13 6h3a2 2 0 0 1 2 2v7" />
                <SvgLine x1={6} x2={6} y1={9} y2={21} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GitPullRequest has no {variant!r} variant; available: outline, solid, mini, micro"
        )
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
            className={className}
            extraProps={props}
            style={{"cornerShape": "squircle"}}
        >
                <SvgCircle cx={18} cy={18} r={3} />
                <SvgCircle cx={6} cy={6} r={3} />
                <SvgPath d="M13 6h3a2 2 0 0 1 2 2v7" />
                <SvgLine x1={6} x2={6} y1={9} y2={21} />
    </Svg>
    )


def GitPullRequestArrow(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant == "solid":
        return (
            <Svg
                width={size}
                height={size}
                viewBox="0 0 24 24"
                fill={color or "currentColor"}
                stroke={color or "currentColor"}
                strokeWidth={1}
                strokeLinecap="round"
                strokeLinejoin="round"
                className={className}
                extraProps={props}
                style={{"cornerShape": "squircle"}}
            >
                <SvgCircle cx={5} cy={6} r={3} />
                <SvgPath d="M5 9v12" />
                <SvgCircle cx={19} cy={18} r={3} />
                <SvgPath d="m15 9-3-3 3-3" />
                <SvgPath d="M12 6h5a2 2 0 0 1 2 2v7" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GitPullRequestArrow has no {variant!r} variant; available: outline, solid, mini, micro"
        )
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
            className={className}
            extraProps={props}
            style={{"cornerShape": "squircle"}}
        >
                <SvgCircle cx={5} cy={6} r={3} />
                <SvgPath d="M5 9v12" />
                <SvgCircle cx={19} cy={18} r={3} />
                <SvgPath d="m15 9-3-3 3-3" />
                <SvgPath d="M12 6h5a2 2 0 0 1 2 2v7" />
    </Svg>
    )


def GitPullRequestClosed(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant == "solid":
        return (
            <Svg
                width={size}
                height={size}
                viewBox="0 0 24 24"
                fill={color or "currentColor"}
                stroke={color or "currentColor"}
                strokeWidth={1}
                strokeLinecap="round"
                strokeLinejoin="round"
                className={className}
                extraProps={props}
                style={{"cornerShape": "squircle"}}
            >
                <SvgPath d="m15.5 3.5 5 5" />
                <SvgPath d="m15.5 8.5 5-5" />
                <SvgPath d="M18 11.62V15" />
                <SvgPath d="M6 9v12" />
                <SvgCircle cx={18} cy={18} r={3} />
                <SvgCircle cx={6} cy={6} r={3} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GitPullRequestClosed has no {variant!r} variant; available: outline, solid, mini, micro"
        )
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
            className={className}
            extraProps={props}
            style={{"cornerShape": "squircle"}}
        >
                <SvgPath d="m15.5 3.5 5 5" />
                <SvgPath d="m15.5 8.5 5-5" />
                <SvgPath d="M18 11.62V15" />
                <SvgPath d="M6 9v12" />
                <SvgCircle cx={18} cy={18} r={3} />
                <SvgCircle cx={6} cy={6} r={3} />
    </Svg>
    )


def GitPullRequestCreate(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant == "solid":
        return (
            <Svg
                width={size}
                height={size}
                viewBox="0 0 24 24"
                fill={color or "currentColor"}
                stroke={color or "currentColor"}
                strokeWidth={1}
                strokeLinecap="round"
                strokeLinejoin="round"
                className={className}
                extraProps={props}
                style={{"cornerShape": "squircle"}}
            >
                <SvgCircle cx={6} cy={6} r={3} />
                <SvgPath d="M6 9v12" />
                <SvgPath d="M13 6h3a2 2 0 0 1 2 2v3" />
                <SvgPath d="M18 15v6" />
                <SvgPath d="M21 18h-6" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GitPullRequestCreate has no {variant!r} variant; available: outline, solid, mini, micro"
        )
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
            className={className}
            extraProps={props}
            style={{"cornerShape": "squircle"}}
        >
                <SvgCircle cx={6} cy={6} r={3} />
                <SvgPath d="M6 9v12" />
                <SvgPath d="M13 6h3a2 2 0 0 1 2 2v3" />
                <SvgPath d="M18 15v6" />
                <SvgPath d="M21 18h-6" />
    </Svg>
    )


def GitPullRequestCreateArrow(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant == "solid":
        return (
            <Svg
                width={size}
                height={size}
                viewBox="0 0 24 24"
                fill={color or "currentColor"}
                stroke={color or "currentColor"}
                strokeWidth={1}
                strokeLinecap="round"
                strokeLinejoin="round"
                className={className}
                extraProps={props}
                style={{"cornerShape": "squircle"}}
            >
                <SvgCircle cx={5} cy={6} r={3} />
                <SvgPath d="M5 9v12" />
                <SvgPath d="m15 9-3-3 3-3" />
                <SvgPath d="M12 6h5a2 2 0 0 1 2 2v3" />
                <SvgPath d="M19 15v6" />
                <SvgPath d="M22 18h-6" />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GitPullRequestCreateArrow has no {variant!r} variant; available: outline, solid, mini, micro"
        )
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
            className={className}
            extraProps={props}
            style={{"cornerShape": "squircle"}}
        >
                <SvgCircle cx={5} cy={6} r={3} />
                <SvgPath d="M5 9v12" />
                <SvgPath d="m15 9-3-3 3-3" />
                <SvgPath d="M12 6h5a2 2 0 0 1 2 2v3" />
                <SvgPath d="M19 15v6" />
                <SvgPath d="M22 18h-6" />
    </Svg>
    )


def GitPullRequestDraft(
    size: int = 24,
    variant: str = "outline",
    color: str | None = None,
    strokeWidth: float = 1.5,
    className: str = "",
    **props: Any,
) -> Element:
    if variant == "solid":
        return (
            <Svg
                width={size}
                height={size}
                viewBox="0 0 24 24"
                fill={color or "currentColor"}
                stroke={color or "currentColor"}
                strokeWidth={1}
                strokeLinecap="round"
                strokeLinejoin="round"
                className={className}
                extraProps={props}
                style={{"cornerShape": "squircle"}}
            >
                <SvgCircle cx={18} cy={18} r={3} />
                <SvgCircle cx={6} cy={6} r={3} />
                <SvgPath d="M18 6V5" />
                <SvgPath d="M18 11v-1" />
                <SvgLine x1={6} x2={6} y1={9} y2={21} />
        </Svg>
        )
    if variant == "mini":
        size = 20
    if variant == "micro":
        size = 16
    if variant not in ("outline", "mini", "micro"):
        raise ValueError(
            f"GitPullRequestDraft has no {variant!r} variant; available: outline, solid, mini, micro"
        )
    return (
        <Svg
            width={size}
            height={size}
            viewBox="0 0 24 24"
            fill="none"
            stroke={color or "currentColor"}
            strokeWidth={strokeWidth}
            strokeLinecap="round"
            strokeLinejoin="round"
            className={className}
            extraProps={props}
            style={{"cornerShape": "squircle"}}
        >
                <SvgCircle cx={18} cy={18} r={3} />
                <SvgCircle cx={6} cy={6} r={3} />
                <SvgPath d="M18 6V5" />
                <SvgPath d="M18 11v-1" />
                <SvgLine x1={6} x2={6} y1={9} y2={21} />
    </Svg>
    )
