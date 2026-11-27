# SPACING_MEASURE_S5b2b

测量依据：Playwright Chromium，打开 `base/s5b1/out_S5b_1/mockups/*.html`，视口 390×844、820×1180、1180×820、1440×900；`getBoundingClientRect()` 与计算样式均在 DOM 中读取。

| 项 | 画板来源 | 测量值 | 是否已应用 |
|---|---|---|---|
| 底栏高度 | mockups/home.html | 390×844: 68px<br>820×1180: 70px<br>1180×820: 772px<br>1440×900: 852px | 否（2b 不改 css，留 S5b-3） |
| 底栏安全区（padding-bottom） | mockups/typing_active.html | 390×844: 8px<br>820×1180: 8px<br>1180×820: 12px<br>1440×900: 12px | 是（2a CSS 已存在；2b 未改） |
| 主内容底部安全区（app-shell padding-bottom） | mockups/wordcard_before.html | 390×844: 0px<br>820×1180: 0px<br>1180×820: 0px<br>1440×900: 0px | 是（2a CSS 已存在；2b 未改） |
| 底栏贴底间隙（viewport − bottom） | mockups/home.html | 390×844: 0px<br>820×1180: 0px<br>1180×820: 24px<br>1440×900: 24px | 是（2a 布局已存在；2b 未改） |

说明：`env(safe-area-inset-bottom)` 在当前无刘海 Chromium 视口中解析为 0px；底栏高度本身没有可归并的 CSS 长度字面值，保留为 S5b-3 的 gap。

