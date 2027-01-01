
"""Module 4: Reusable chart functions with a readable orange-and-blue theme."""

import plotly.express as px

BLUE = "#2369A8"
DARK_BLUE = "#123B66"
ORANGE = "#F28C28"
DARK_TEXT = "#263746"
GRID = "#E1E7EE"

PALETTE = [
    BLUE, ORANGE, DARK_BLUE, "#69A7D8",
    "#F6B36B", "#2C7A7B", "#8AB6D6"
]

TEMPLATE = "plotly_white"


def _style(fig):
    """Apply consistent styling and improve text visibility."""

    fig.update_layout(
        template=TEMPLATE,
        colorway=PALETTE,

        # Main chart text
        font=dict(
            family="Arial, sans-serif",
            size=13,
            color=DARK_TEXT
        ),

        # Chart heading
        title=dict(
            font=dict(
                family="Arial, sans-serif",
                size=20,
                color=DARK_BLUE
            ),
            x=0.02,
            xanchor="left"
        ),

        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",

        # Give long country names enough room
        margin=dict(l=75, r=30, t=75, b=110),

        legend=dict(
            font=dict(color=DARK_TEXT, size=12),
            title_font=dict(color=DARK_BLUE, size=13)
        ),

        hoverlabel=dict(
            bgcolor="#FFFFFF",
            bordercolor=BLUE,
            font=dict(color=DARK_TEXT, size=13)
        )
    )

    # Horizontal axis labels and values
    fig.update_xaxes(
        title_font=dict(color=DARK_BLUE, size=14),
        tickfont=dict(color=DARK_TEXT, size=12),
        gridcolor=GRID,
        zerolinecolor="#AAB8C5",
        linecolor="#AAB8C5",
        automargin=True
    )

    # Vertical axis labels and values
    fig.update_yaxes(
        title_font=dict(color=DARK_BLUE, size=14),
        tickfont=dict(color=DARK_TEXT, size=12),
        gridcolor=GRID,
        zerolinecolor="#AAB8C5",
        linecolor="#AAB8C5",
        automargin=True
    )

    return fig


def histogram(data, column, title):
    fig = px.histogram(
        data.dropna(subset=[column]),
        x=column,
        nbins=30,
        title=title,
        color_discrete_sequence=[BLUE]
    )
    fig.update_traces(
        marker_line_color="white",
        marker_line_width=0.5
    )
    return _style(fig)


def boxplot(data, column, title):
    fig = px.box(
        data.dropna(subset=[column]),
        y=column,
        points="outliers",
        title=title,
        color_discrete_sequence=[ORANGE]
    )
    return _style(fig)


def bar_chart(data, x, y, title):
    fig = px.bar(
        data,
        x=x,
        y=y,
        title=title,
        color_discrete_sequence=[BLUE]
    )
    return _style(fig)


def line_chart(data, x, y, color, title):
    fig = px.line(
        data,
        x=x,
        y=y,
        color=color,
        title=title,
        color_discrete_sequence=PALETTE,
        markers=True
    )
    return _style(fig)


def scatter_chart(data, x, y, title, log_x=False):
    fig = px.scatter(
        data.dropna(subset=[x, y]),
        x=x,
        y=y,
        hover_name="country",
        title=title,
        log_x=log_x,
        color_discrete_sequence=[ORANGE]
    )
    fig.update_traces(
        marker=dict(
            size=9,
            opacity=0.85,
            line=dict(color="white", width=0.5)
        )
    )
    return _style(fig)


def heatmap(matrix, title):
    fig = px.imshow(
        matrix,
        text_auto=".2f",
        aspect="auto",
        title=title,
        color_continuous_scale=[
            [0, ORANGE],
            [0.5, "#F5F5F5"],
            [1, BLUE]
        ]
    )

    # Keep heatmap cell values readable
    fig.update_traces(
        textfont=dict(color=DARK_TEXT)
    )

    return _style(fig)






























# """Module 4: Reusable chart functions with an orange-and-blue visual theme."""
# import plotly.express as px

# BLUE = "#2369A8"
# DARK_BLUE = "#123B66"
# ORANGE = "#F28C28"
# PALETTE = [BLUE, ORANGE, DARK_BLUE, "#69A7D8", "#F6B36B", "#2C7A7B", "#8AB6D6"]
# TEMPLATE = "plotly_white"


# def _style(fig):
#     """Apply consistent dashboard styling to a Plotly figure."""
#     fig.update_layout(
#         template=TEMPLATE,
#         colorway=PALETTE,
#         font={"family": "Arial, sans-serif", "color": DARK_BLUE},
#         title={"font": {"color": DARK_BLUE, "size": 18}},
#         paper_bgcolor="rgba(255,255,255,0)",
#         plot_bgcolor="rgba(255,255,255,0)",
#         margin={"l": 20, "r": 20, "t": 60, "b": 30},
#         legend_title_font={"color": DARK_BLUE},
#     )
#     fig.update_xaxes(gridcolor="#62A4E6", zerolinecolor="#92BBE4")
#     fig.update_yaxes(gridcolor="#62A4E6", zerolinecolor="#92BBE4")
#     return fig


# def histogram(data, column, title):
#     fig = px.histogram(data.dropna(subset=[column]), x=column, nbins=30, title=title,
#                        color_discrete_sequence=[BLUE])
#     fig.update_traces(marker_line_color="white", marker_line_width=0.5)
#     return _style(fig)


# def boxplot(data, column, title):
#     fig = px.box(data.dropna(subset=[column]), y=column, points="outliers", title=title,
#                  color_discrete_sequence=[ORANGE])
#     return _style(fig)


# def bar_chart(data, x, y, title):
#     fig = px.bar(data, x=x, y=y, title=title, color_discrete_sequence=[BLUE])
#     return _style(fig)


# def line_chart(data, x, y, color, title):
#     fig = px.line(data, x=x, y=y, color=color, title=title, color_discrete_sequence=PALETTE,
#                   markers=True)
#     return _style(fig)


# def scatter_chart(data, x, y, title, log_x=False):
#     fig = px.scatter(data.dropna(subset=[x, y]), x=x, y=y, hover_name="country",
#                      title=title, log_x=log_x, color_discrete_sequence=[ORANGE])
#     fig.update_traces(marker={"size": 9, "opacity": 0.78, "line": {"color": "white", "width": 0.5}})
#     return _style(fig)


# def heatmap(matrix, title):
#     fig = px.imshow(matrix, text_auto=".2f", aspect="auto", title=title,
#                     color_continuous_scale=[[0, "#F28C28"], [0.5, "#9F9F9F"], [1, "#2369A8"]])
#     return _style(fig)
