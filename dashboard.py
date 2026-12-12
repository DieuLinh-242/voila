from __future__ import annotations

import io
from typing import Optional

import ipywidgets as widgets
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from IPython.display import HTML, clear_output, display

INK = "#15232b"
TEAL = "#0e7c86"
AMBER = "#e8a33d"
MUTED = "#5d6b73"
LINE = "#dde3e6"

plt.rcParams.update({
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "axes.edgecolor": LINE,
    "axes.labelcolor": MUTED,
    "axes.titleweight": "bold",
    "axes.titlesize": 13,
    "axes.titlecolor": INK,
    "axes.titlelocation": "left",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.color": "#edf0f2",
    "grid.linewidth": 0.8,
    "axes.axisbelow": True,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "axes.prop_cycle": plt.cycler(color=[TEAL, AMBER]),
})

STYLE = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700&display=swap');
body { background: #f4f6f7 !important; }
.csv-app, .csv-app * { font-family: 'Be Vietnam Pro', system-ui, sans-serif; }
.csv-app { color: #15232b; }
.csv-hero { display: flex; align-items: center; justify-content: space-between; gap: 24px;
  background: #15232b; color: #fff; padding: 28px 32px; border-radius: 12px; }
.csv-hero h1 { margin: 0 0 8px; font-size: 26px; font-weight: 700; letter-spacing: -0.01em; color: #fff; }
.csv-hero p { margin: 0; color: #a9b8bf; font-size: 14.5px; line-height: 1.55; max-width: 520px; }
.csv-hero svg { flex: 0 0 auto; }
.csv-card { background: #fff; border: 1px solid #dde3e6; border-radius: 12px; padding: 20px 24px; }
.csv-card h3 { margin: 0 0 4px; font-size: 15px; font-weight: 600; }
.csv-hint { color: #5d6b73; font-size: 13px; margin: 0; }
.csv-status { font-size: 13.5px; padding: 8px 0 0; }
.csv-status .ok { color: #137a4b; font-weight: 600; }
.csv-status .err { color: #b3261e; font-weight: 600; }
.csv-status .idle { color: #5d6b73; }
.csv-kpis { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  background: #fff; border: 1px solid #dde3e6; border-radius: 12px; overflow: hidden; }
.csv-kpis div { padding: 16px 22px; border-right: 1px solid #dde3e6; }
.csv-kpis div:last-child { border-right: 0; }
.csv-kpis b { display: block; font-size: 24px; font-weight: 700; color: #0e7c86; font-variant-numeric: tabular-nums; }
.csv-kpis span { font-size: 12.5px; color: #5d6b73; }
.csv-title { font-size: 14px; font-weight: 600; margin: 4px 0 10px; }
.csv-empty { color: #5d6b73; font-size: 13.5px; padding: 28px 0; }
.tbl-wrap { overflow: auto; max-width: 100%; border: 1px solid #dde3e6; border-radius: 8px; }
table.tbl { border-collapse: collapse; width: 100%; font-size: 13px; font-variant-numeric: tabular-nums; }
table.tbl th { background: #f4f6f7; color: #15232b; font-weight: 600; text-align: right; padding: 9px 14px;
  border-bottom: 1px solid #dde3e6; white-space: nowrap; }
table.tbl td { text-align: right; padding: 8px 14px; border-bottom: 1px solid #eef1f3; color: #2b3a43; white-space: nowrap; }
table.tbl th:first-child, table.tbl td:first-child { text-align: left; }
table.tbl tbody tr:last-child td { border-bottom: 0; }
table.tbl tbody tr:hover td { background: #f9fbfb; }
.csv-app .jupyter-button { border-radius: 8px !important; font-weight: 600; box-shadow: none !important; border: 0 !important; }
.csv-app .jupyter-button.csv-primary { background: #0e7c86 !important; color: #fff !important; }
.csv-app .jupyter-button.csv-primary:hover { background: #0b666e !important; }
.csv-app .jupyter-button.csv-ghost { background: #eef3f4 !important; color: #15232b !important; }
.csv-app .jupyter-button.csv-ghost:hover { background: #e1eaec !important; }
.csv-app .jupyter-button:focus-visible { outline: 2px solid #e8a33d; outline-offset: 2px; }
.csv-app .widget-label { color: #5d6b73; font-size: 13px; }
.csv-app select, .csv-app input[type=number] { border-radius: 6px; border: 1px solid #c9d2d6; }
.csv-app .lm-TabBar-tab, .csv-app .p-TabBar-tab { font-size: 14px; font-weight: 600; color: #5d6b73; min-width: 110px; }
.csv-app .lm-TabBar-tab.lm-mod-current, .csv-app .p-TabBar-tab.p-mod-current { color: #0e7c86; }
@media (max-width: 720px) {
  .csv-hero { padding: 20px; }
  .csv-hero svg { display: none; }
}
</style>
"""

HERO = """
<div class="csv-hero">
  <div>
    <h1>Phân tích thống kê dữ liệu CSV</h1>
    <p>Tải lên một file CSV, chọn các biến cần xem, tính thống kê mô tả và vẽ biểu đồ ngay trên trình duyệt.</p>
  </div>
  <svg width="132" height="84" viewBox="0 0 132 84" aria-hidden="true">
    <rect x="4" y="52" width="16" height="30" rx="3" fill="#0e7c86"/>
    <rect x="28" y="34" width="16" height="48" rx="3" fill="#0e7c86"/>
    <rect x="52" y="10" width="16" height="72" rx="3" fill="#e8a33d"/>
    <rect x="76" y="28" width="16" height="54" rx="3" fill="#0e7c86"/>
    <rect x="100" y="48" width="16" height="34" rx="3" fill="#0e7c86"/>
  </svg>
</div>
"""


class CsvStatisticsDashboard:
    MAX_FILE_SIZE = 15 * 1024 * 1024
    MAX_ROWS = 300_000
    MAX_COLUMNS = 200
    ENCODINGS = ("utf-8-sig", "utf-8", "cp1258", "latin1")

    def __init__(self) -> None:
        self.df: Optional[pd.DataFrame] = None
        self.file_name: Optional[str] = None
        self._create_widgets()
        self._register_callbacks()
        self._set_data_controls(False)
        self._show_placeholders()

    def _create_widgets(self) -> None:
        self.style = widgets.HTML(STYLE)
        self.hero = widgets.HTML(HERO)

        self.upload = widgets.FileUpload(
            accept=".csv,text/csv", multiple=False,
            description="Chọn file CSV", icon="upload",
        )
        self.upload.add_class("csv-primary")
        self.reload_button = widgets.Button(description="Đọc lại", icon="refresh")
        self.reload_button.add_class("csv-ghost")
        self.separator = widgets.Dropdown(
            options=[("Tự động", "auto"), ("Dấu phẩy", ","),
                     ("Dấu chấm phẩy", ";"), ("Tab", "\t"), ("Gạch đứng", "|")],
            value="auto", description="Phân cách:",
            layout=widgets.Layout(width="230px"),
        )
        self.decimal = widgets.Dropdown(
            options=[("Dấu chấm", "."), ("Dấu phẩy", ",")],
            value=".", description="Thập phân:",
            layout=widgets.Layout(width="230px"),
        )
        self.status = widgets.HTML(
            "<div class='csv-status'><span class='idle'>Chưa có dữ liệu.</span></div>"
        )
        self.kpis = widgets.HTML("")

        self.numeric_only = widgets.Checkbox(
            value=False, description="Chỉ hiện cột số", indent=False
        )
        self.column_selector = widgets.SelectMultiple(
            options=[], description="", rows=10,
            layout=widgets.Layout(width="100%"),
        )
        self.table_size = widgets.Dropdown(
            options=[5, 10, 20, 50, 100], value=10, description="Số dòng:",
            layout=widgets.Layout(width="170px"),
        )
        self.show_index = widgets.Checkbox(
            value=False, description="Hiện chỉ số dòng", indent=False
        )
        self.show_table_button = widgets.Button(description="Hiện bảng", icon="table")
        self.show_table_button.add_class("csv-primary")

        self.statistic_selector = widgets.SelectMultiple(
            options=[("Số hợp lệ", "count"), ("Số thiếu", "missing"),
                     ("Trung bình", "mean"), ("Độ lệch chuẩn", "std"),
                     ("Nhỏ nhất", "min"), ("Q1", "q1"),
                     ("Trung vị", "median"), ("Q3", "q3"),
                     ("Lớn nhất", "max"), ("Số giá trị khác nhau", "nunique")],
            value=("count", "missing", "mean", "std", "min", "median", "max"),
            description="", rows=10, layout=widgets.Layout(width="100%"),
        )
        self.calculate_button = widgets.Button(description="Tính thống kê", icon="calculator")
        self.calculate_button.add_class("csv-primary")

        self.chart_type = widgets.Dropdown(
            options=[("Histogram", "hist"), ("Boxplot", "box"),
                     ("Scatter", "scatter"), ("Đường", "line"), ("Cột", "bar")],
            value="hist", description="Biểu đồ:",
            layout=widgets.Layout(width="100%"),
        )
        self.x_column = widgets.Dropdown(
            options=[], description="Trục X:", layout=widgets.Layout(width="100%")
        )
        self.y_column = widgets.Dropdown(
            options=[], description="Trục Y:", layout=widgets.Layout(width="100%")
        )
        self.bins = widgets.IntSlider(
            value=20, min=5, max=100, step=5, description="Số lớp:",
            continuous_update=False, layout=widgets.Layout(width="100%"),
        )
        self.figure_width = widgets.FloatSlider(
            value=9, min=5, max=16, step=0.5, description="Rộng:",
            continuous_update=False, layout=widgets.Layout(width="100%"),
        )
        self.figure_height = widgets.FloatSlider(
            value=5, min=3, max=10, step=0.5, description="Cao:",
            continuous_update=False, layout=widgets.Layout(width="100%"),
        )
        self.plot_button = widgets.Button(description="Vẽ biểu đồ", icon="bar-chart")
        self.plot_button.add_class("csv-primary")

        self.summary_output = widgets.Output()
        self.table_output = widgets.Output()
        self.statistics_output = widgets.Output()
        self.chart_output = widgets.Output()

        upload_card = widgets.VBox([
            widgets.HTML(
                "<h3>Dữ liệu đầu vào</h3>"
                "<p class='csv-hint'>Hỗ trợ file .csv tối đa 15 MB, 300.000 dòng, 200 cột.</p>"
            ),
            widgets.HBox(
                [self.upload, self.reload_button, self.separator, self.decimal],
                layout=widgets.Layout(
                    flex_flow="row wrap", align_items="center", gap="12px",
                    margin="14px 0 0",
                ),
            ),
            self.status,
        ])
        upload_card.add_class("csv-card")

        side = lambda: widgets.Layout(flex="0 0 280px", min_width="240px")
        main = lambda: widgets.Layout(flex="1 1 460px", min_width="300px", overflow="auto")
        row = lambda: widgets.Layout(flex_flow="row wrap", gap="24px", width="100%")

        data_tab = widgets.HBox([
            widgets.VBox([
                widgets.HTML("<div class='csv-title'>Chọn cột</div>"),
                self.numeric_only,
                self.column_selector,
                widgets.HBox(
                    [self.table_size],
                    layout=widgets.Layout(margin="8px 0 0"),
                ),
                self.show_index,
                self.show_table_button,
            ], layout=side()),
            widgets.VBox([
                self.table_output,
                widgets.HTML("<div class='csv-title' style='margin-top:22px'>Cấu trúc dữ liệu</div>"),
                self.summary_output,
            ], layout=main()),
        ], layout=row())

        stats_tab = widgets.HBox([
            widgets.VBox([
                widgets.HTML("<div class='csv-title'>Chọn thống kê</div>"),
                self.statistic_selector,
                self.calculate_button,
            ], layout=side()),
            widgets.VBox([self.statistics_output], layout=main()),
        ], layout=row())

        chart_tab = widgets.HBox([
            widgets.VBox([
                widgets.HTML("<div class='csv-title'>Thiết lập biểu đồ</div>"),
                self.chart_type, self.x_column, self.y_column,
                self.bins, self.figure_width, self.figure_height,
                self.plot_button,
            ], layout=side()),
            widgets.VBox([self.chart_output], layout=main()),
        ], layout=row())

        self.tabs = widgets.Tab(children=[data_tab, stats_tab, chart_tab])
        for index, name in enumerate(["Bảng dữ liệu", "Thống kê mô tả", "Biểu đồ"]):
            self.tabs.set_title(index, name)
        tabs_card = widgets.VBox([self.tabs])
        tabs_card.add_class("csv-card")

        self.root = widgets.VBox(
            [self.style, self.hero, upload_card, self.kpis, tabs_card],
            layout=widgets.Layout(
                width="100%", max_width="1200px", margin="0 auto",
                padding="24px 16px 40px", gap="16px",
            ),
        )
        self.root.add_class("csv-app")

    def _register_callbacks(self) -> None:
        self.upload.observe(self._on_upload, names="value")
        self.reload_button.on_click(self._on_reload)
        self.numeric_only.observe(self._on_numeric_filter, names="value")
        self.show_table_button.on_click(self._show_table)
        self.calculate_button.on_click(self._calculate_statistics)
        self.plot_button.on_click(self._draw_chart)
        self.chart_type.observe(self._update_chart_controls, names="value")

    def _data_controls(self):
        return [
            self.column_selector, self.numeric_only, self.table_size,
            self.show_index, self.show_table_button, self.statistic_selector,
            self.calculate_button, self.chart_type, self.x_column,
            self.y_column, self.bins, self.figure_width, self.figure_height,
            self.plot_button,
        ]

    def _set_data_controls(self, enabled: bool) -> None:
        for control in self._data_controls():
            control.disabled = not enabled
        self.reload_button.disabled = not bool(self.upload.value)

    @staticmethod
    def _empty(message: str) -> str:
        return f"<div class='csv-empty'>{message}</div>"

    def _show_placeholders(self) -> None:
        message = "Tải lên file CSV để bắt đầu."
        for output in (self.table_output, self.statistics_output, self.chart_output):
            with output:
                clear_output(wait=True)
                display(HTML(self._empty(message)))
        with self.summary_output:
            clear_output(wait=True)

    @staticmethod
    def _table_html(frame: pd.DataFrame, index: bool = True) -> str:
        body = frame.to_html(
            classes="tbl", border=0, escape=True, index=index, na_rep="–"
        )
        return f"<div class='tbl-wrap'>{body}</div>"

    @staticmethod
    def _extract_uploaded_file(upload_value):
        if not upload_value:
            return None, None
        if isinstance(upload_value, dict):
            name = next(iter(upload_value))
            return name, bytes(upload_value[name]["content"])
        info = upload_value[0]
        return info.get("name", "uploaded.csv"), bytes(info["content"])

    @classmethod
    def _read_csv_bytes(cls, content: bytes, separator: str, decimal: str):
        for encoding in cls.ENCODINGS:
            options = dict(encoding=encoding, decimal=decimal)
            if separator == "auto":
                options.update(sep=None, engine="python")
            else:
                options.update(sep=separator)
            try:
                return pd.read_csv(io.BytesIO(content), **options)
            except pd.errors.EmptyDataError:
                raise ValueError("File không chứa dữ liệu.")
            except (UnicodeDecodeError, pd.errors.ParserError):
                continue
        raise ValueError("Không đọc được CSV. Hãy kiểm tra mã hóa và dấu phân cách.")

    def _on_upload(self, change) -> None:
        self._load_uploaded_file()

    def _on_reload(self, button) -> None:
        self._load_uploaded_file()

    def _load_uploaded_file(self) -> None:
        name, content = self._extract_uploaded_file(self.upload.value)
        self.reload_button.disabled = content is None
        if content is None:
            return
        if len(content) > self.MAX_FILE_SIZE:
            self._show_error("File vượt giới hạn 15 MB.")
            return
        try:
            df = self._read_csv_bytes(
                content, self.separator.value, self.decimal.value
            )
        except Exception as error:
            self._show_error(str(error))
            return
        if df.empty:
            self._show_error("File không chứa dữ liệu.")
            return
        if len(df) > self.MAX_ROWS:
            self._show_error(f"File vượt giới hạn {self.MAX_ROWS:,} dòng.")
            return
        if df.shape[1] > self.MAX_COLUMNS:
            self._show_error(f"File vượt giới hạn {self.MAX_COLUMNS} cột.")
            return
        df.columns = [str(column) for column in df.columns]
        self.df, self.file_name = df, name
        self.status.value = (
            "<div class='csv-status'><span class='ok'>Đã đọc xong:</span> "
            f"{self._escape(name)}</div>"
        )
        self._update_kpis()
        self._set_data_controls(True)
        self._refresh_column_controls()
        self._show_data_summary()
        self._show_table(None)
        self._calculate_statistics(None)
        self._draw_chart(None)

    @staticmethod
    def _escape(text: str) -> str:
        return (
            str(text).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        )

    def _show_error(self, message: str) -> None:
        self.df = None
        self.status.value = (
            "<div class='csv-status'><span class='err'>Lỗi:</span> "
            f"{self._escape(message)}</div>"
        )
        self.kpis.value = ""
        self._set_data_controls(False)
        self._show_placeholders()

    def _update_kpis(self) -> None:
        df = self.df
        numeric = len(df.select_dtypes(include=np.number).columns)
        missing = int(df.isna().sum().sum())
        items = [
            (f"{df.shape[0]:,}", "Số dòng"),
            (f"{df.shape[1]:,}", "Số cột"),
            (f"{numeric:,}", "Cột số"),
            (f"{missing:,}", "Ô bị thiếu"),
        ]
        cells = "".join(f"<div><b>{value}</b><span>{label}</span></div>" for value, label in items)
        self.kpis.value = f"<div class='csv-kpis'>{cells}</div>"

    def _numeric_columns(self):
        return list(self.df.select_dtypes(include=np.number).columns)

    def _refresh_column_controls(self) -> None:
        if self.df is None:
            return
        all_columns = list(self.df.columns)
        numeric_columns = self._numeric_columns()
        shown = numeric_columns if self.numeric_only.value else all_columns
        self.column_selector.options = shown
        self.column_selector.value = tuple(shown[:5])
        self.x_column.options = all_columns
        self.y_column.options = numeric_columns or all_columns
        if all_columns:
            self.x_column.value = all_columns[0]
        if self.y_column.options:
            self.y_column.value = self.y_column.options[0]
        self._update_chart_controls()

    def _on_numeric_filter(self, change) -> None:
        self._refresh_column_controls()

    def _show_data_summary(self) -> None:
        summary = pd.DataFrame({
            "Kiểu dữ liệu": self.df.dtypes.astype(str),
            "Hợp lệ": self.df.notna().sum(),
            "Thiếu": self.df.isna().sum(),
            "Phân biệt": self.df.nunique(dropna=True),
        })
        summary.index.name = "Cột"
        with self.summary_output:
            clear_output(wait=True)
            display(HTML(self._table_html(summary)))

    def _selected_columns(self):
        if self.df is None:
            return []
        return list(self.column_selector.value) or list(self.df.columns)

    def _show_table(self, button) -> None:
        if self.df is None:
            return
        table = self.df.loc[:, self._selected_columns()].head(self.table_size.value)
        with self.table_output:
            clear_output(wait=True)
            display(HTML(f"<div class='csv-title'>{len(table)} dòng đầu tiên</div>"))
            display(HTML(self._table_html(table, index=self.show_index.value)))

    @staticmethod
    def _column_statistic(series: pd.Series, statistic: str):
        if statistic == "count":
            return series.count()
        if statistic == "missing":
            return series.isna().sum()
        if statistic == "nunique":
            return series.nunique(dropna=True)
        numeric = pd.to_numeric(series, errors="coerce")
        if numeric.notna().sum() == 0:
            return np.nan
        functions = {
            "mean": numeric.mean, "std": numeric.std, "min": numeric.min,
            "q1": lambda: numeric.quantile(0.25), "median": numeric.median,
            "q3": lambda: numeric.quantile(0.75), "max": numeric.max,
        }
        return functions[statistic]()

    def _calculate_statistics(self, button) -> None:
        if self.df is None:
            return
        statistics = list(self.statistic_selector.value)
        if not statistics:
            with self.statistics_output:
                clear_output(wait=True)
                display(HTML(self._empty("Hãy chọn ít nhất một thống kê.")))
            return
        labels = {value: label for label, value in self.statistic_selector.options}
        columns = self._selected_columns()
        result = pd.DataFrame(index=columns)
        for statistic in statistics:
            result[labels[statistic]] = [
                self._column_statistic(self.df[column], statistic)
                for column in columns
            ]
        result.index.name = "Biến"
        with self.statistics_output:
            clear_output(wait=True)
            display(HTML("<div class='csv-title'>Kết quả thống kê</div>"))
            display(HTML(self._table_html(result.round(4))))

    def _update_chart_controls(self, change=None) -> None:
        chart = self.chart_type.value
        self.bins.layout.display = "" if chart == "hist" else "none"
        self.x_column.disabled = self.df is None or chart in {"hist", "box"}
        self.y_column.description = "Cột:" if chart in {"hist", "box"} else "Trục Y:"

    def _numeric_values(self, column):
        values = pd.to_numeric(self.df[column], errors="coerce").dropna()
        if values.empty:
            raise ValueError(f"Cột '{column}' không có giá trị số.")
        return values

    def _draw_chart(self, button) -> None:
        if self.df is None:
            return
        chart, x_col, y_col = (
            self.chart_type.value, self.x_column.value, self.y_column.value
        )
        with self.chart_output:
            clear_output(wait=True)
            fig = None
            try:
                fig, ax = plt.subplots(
                    figsize=(self.figure_width.value, self.figure_height.value)
                )
                if chart == "hist":
                    ax.hist(self._numeric_values(y_col), bins=self.bins.value,
                            color=TEAL, edgecolor="white", linewidth=0.8)
                    ax.set(xlabel=y_col, ylabel="Tần số",
                           title=f"Phân bố của {y_col}")
                elif chart == "box":
                    ax.boxplot(
                        self._numeric_values(y_col), tick_labels=[y_col],
                        patch_artist=True, widths=0.4,
                        boxprops=dict(facecolor="#cfe7ea", edgecolor=TEAL),
                        medianprops=dict(color=AMBER, linewidth=2),
                        whiskerprops=dict(color=TEAL),
                        capprops=dict(color=TEAL),
                        flierprops=dict(markeredgecolor=TEAL),
                    )
                    ax.set(ylabel="Giá trị", title=f"Boxplot của {y_col}")
                elif chart in {"scatter", "line"}:
                    data = self.df[[x_col, y_col]].copy()
                    data[y_col] = pd.to_numeric(data[y_col], errors="coerce")
                    data = data.dropna()
                    if data.empty:
                        raise ValueError("Không có dữ liệu hợp lệ để vẽ.")
                    if chart == "scatter":
                        ax.scatter(data[x_col], data[y_col], color=TEAL,
                                   alpha=0.8, edgecolor="white", s=46)
                    else:
                        ax.plot(data[x_col], data[y_col], color=TEAL,
                                marker="o", markersize=4, linewidth=1.8)
                    ax.set(xlabel=x_col, ylabel=y_col,
                           title=f"{y_col} theo {x_col}")
                else:
                    data = self.df[[x_col, y_col]].copy()
                    data[y_col] = pd.to_numeric(data[y_col], errors="coerce")
                    grouped = data.dropna().groupby(x_col)[y_col].mean().head(30)
                    if grouped.empty:
                        raise ValueError("Không có dữ liệu hợp lệ để vẽ.")
                    ax.bar(grouped.index.astype(str), grouped.values, color=TEAL)
                    if len(grouped) > 6:
                        plt.setp(ax.get_xticklabels(), rotation=45, ha="right")
                    ax.set(xlabel=x_col, ylabel=f"Trung bình {y_col}",
                           title=f"Trung bình {y_col} theo {x_col}")
                fig.tight_layout()
                plt.show()
            except Exception as error:
                display(HTML(
                    f"<div class='csv-empty' style='color:#b3261e'>"
                    f"Không thể vẽ biểu đồ: {self._escape(error)}</div>"
                ))
            finally:
                if fig is not None:
                    plt.close(fig)

    def display(self) -> None:
        display(self.root)


def create_app() -> CsvStatisticsDashboard:
    app = CsvStatisticsDashboard()
    app.display()
    return app
