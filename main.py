import os
import flet as ft
import flet_video as ftv

def main(page: ft.Page):

    # =========================================================
    # PAGE SETTINGS (Optimized for Fixed Header Layout)
    # =========================================================
    page.title = "Nderura Hitjitevi - Mechanical Engineering Portfolio"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 0
    page.spacing = 0
    page.bgcolor = "#f0f4f8"
    page.scroll = None

    # =========================================================
    # PREMIUM DARK BLUE COLOR PALETTE
    # =========================================================
    PRIMARY_BLUE = "#1a365d"        # Deep Navy Blue
    ACCENT_BLUE = "#2c5282"         # Medium Blue
    DEEP_NAVY = "#0f2442"           # Darker Navy for text/buttons
    LIGHT_BG = "#f0f4f8"            # Soft light blue-tint background
    SECTION_BLUE = "#e2e8f0"
    SECTION_DEEP = "#cbd5e1"
    BG_WHITE = "#ffffff"
    TEXT_GREY = "#1e293b"
    AVATAR_BG = "#e2e8f0"
    SUBTEXT_GREY = "#475569"
    CARD_BG = "#ffffff"
    BORDER_COLOR = "#90cdf4"
    
    DARK_CARD_BG = "#1a365d"
    DARK_TEXT_WHITE = "#ffffff"
    NAV_INACTIVE = "#90cdf4"
    OVERLAY_BLUE = "#2c5282"
    PROGRESS_TRACK = "#e2e8f0"
    SHADOW_BLUE = "#4299e1"
    CERT_HINT = "#bee3f8"

    def open_certificate_zoom(title: str, image_file: str):
        zoom_dialog = ft.AlertDialog(
            modal=True,
            title=ft.Text(title, color=PRIMARY_BLUE, weight=ft.FontWeight.BOLD),
            content=ft.Container(
                width=900,
                height=620,
                bgcolor=BG_WHITE,
                padding=10,
                border_radius=8,
                content=ft.Image(src=f"/images/{image_file}", fit="contain"),
            ),
            actions=[
                ft.TextButton("Close", on_click=lambda e: close_certificate_zoom(zoom_dialog)),
            ],
            actions_alignment=ft.MainAxisAlignment.END,
        )
        page.open(zoom_dialog)

    def close_certificate_zoom(dialog):
        page.close(dialog)

    def get_uniform_border(width: int, color: str):
        return ft.Border(
            top=ft.BorderSide(width, color),
            bottom=ft.BorderSide(width, color),
            left=ft.BorderSide(width, color),
            right=ft.BorderSide(width, color),
        )

    # =========================================================
    # PREMIUM COMPONENT BUILDERS
    # =========================================================
    def create_section_header(title: str, subtitle: str):
        return ft.Column(
            spacing=8,
            controls=[
                ft.Text(
                    title, 
                    size=28, 
                    weight=ft.FontWeight.BOLD, 
                    color=PRIMARY_BLUE, 
                    style=ft.TextStyle(letter_spacing=1.2)
                ),
                ft.Text(subtitle, size=15, color=TEXT_GREY),
                ft.Container(height=4, width=60, bgcolor=ACCENT_BLUE, border_radius=2),
                ft.Container(height=15)
            ]
        )

    def create_skill_chip(label: str, level: float):
        return ft.Container(
            bgcolor=BG_WHITE,
            padding=ft.Padding(16, 12, 16, 12),
            border_radius=8,
            border=get_uniform_border(1, BORDER_COLOR),
            content=ft.Column([
                ft.Row([
                    ft.Text(label, weight=ft.FontWeight.W_600, color=DEEP_NAVY, size=14),
                    ft.Text(f"{int(level*100)}%", weight=ft.FontWeight.BOLD, color=PRIMARY_BLUE, size=12)
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Container(height=6),
                ft.Stack([
                    ft.Container(height=4, bgcolor=PROGRESS_TRACK, border_radius=2, expand=True),
                    ft.Container(height=4, bgcolor=PRIMARY_BLUE, border_radius=2, width=120 * level)
                ])
            ])
        )

    def create_info_card(title: str, body: str, icon=ft.Icons.CHECK_CIRCLE):
        return ft.Container(
            bgcolor=BG_WHITE,
            padding=20,
            border_radius=8,
            border=get_uniform_border(1, BORDER_COLOR),
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Row([
                        ft.Icon(icon, color=PRIMARY_BLUE, size=24),
                        ft.Text(title, size=16, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                    ]),
                    ft.Text(body, color=TEXT_GREY, size=13),
                ],
            ),
        )

    # =========================================================
    # NAVIGATION SYSTEM
    # =========================================================
    current_page_key = {"value": "overview"}
    nav_buttons = {}

    def build_page_view(section_control, page_key):
        return ft.Column(
            key=f"page-{page_key}",
            expand=True,
            scroll=ft.ScrollMode.ALWAYS,
            spacing=0,
            controls=[section_control],
        )

    def navigate_to(page_key):
        current_page_key["value"] = page_key
        page_switcher.content = build_page_view(portfolio_pages[page_key], page_key)
        for key, button in nav_buttons.items():
            button.style = ft.ButtonStyle(
                color=BG_WHITE if key == page_key else NAV_INACTIVE,
                overlay_color=OVERLAY_BLUE,
            )
        page.update()

    # =========================================================
    # SECTIONS DEFINITIONS
    # =========================================================
    
    # 1. Overview Section - Enhanced with more content
    hero_section = ft.Container(
        key="overview",
        bgcolor=LIGHT_BG,
        padding=ft.Padding(50, 60, 50, 60),
        content=ft.Column(
            spacing=30,
            controls=[
                ft.ResponsiveRow(
                    controls=[
                        ft.Column(
                            col={"sm": 12, "md": 7},
                            spacing=15,
                            controls=[
                                ft.Text(
                                    "MECHANICAL ENGINEERING STUDENT @ UNAM", 
                                    size=13, 
                                    weight=ft.FontWeight.W_600, 
                                    color=ACCENT_BLUE, 
                                    style=ft.TextStyle(letter_spacing=1.5)
                                ),
                                ft.Text("Nderura Hitjitevi", size=42, weight=ft.FontWeight.BOLD, color=PRIMARY_BLUE),
                                ft.Divider(color=PRIMARY_BLUE, thickness=1.5),
                                ft.Text("Phone: +264 81 652 4527  |  Email: nderurahitjitevi@gmail.com", size=14, weight=ft.FontWeight.W_500, color=DEEP_NAVY),
                                ft.Text("Mechanical Engineering student specializing in Thermodynamics, Fluid Mechanics, Solid Mechanics, HVAC Systems, and Computational Fluid Dynamics (CFD). Passionate about designing innovative mechanical systems for real-world applications.", size=16, color=TEXT_GREY),
                                ft.Container(height=10),
                                ft.ElevatedButton(
                                    "Download CV (PDF)",
                                    icon=ft.Icons.DOWNLOAD,
                                    bgcolor=PRIMARY_BLUE,
                                    color=BG_WHITE,
                                    url="/cv.pdf",
                                    style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=6)),
                                ),
                            ],
                        ),
                        ft.Column(
                            col={"sm": 12, "md": 5},
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            alignment=ft.MainAxisAlignment.CENTER,
                            controls=[
                                ft.Container(
                                    width=220,
                                    height=220,
                                    border_radius=110,
                                    bgcolor=AVATAR_BG,
                                    alignment=ft.Alignment(0, 0),
                                    border=get_uniform_border(4, PRIMARY_BLUE),
                                    content=ft.Image(src="/images/profile.jpeg", width=220, height=220, border_radius=110, fit="cover"),
                                ),
                                ft.Container(height=8),
                                ft.Text("Mechanical Engineering - Class of 2026", size=12, color=SUBTEXT_GREY, italic=True),
                            ],
                        ),
                    ]
                ),
                
                # Quick Stats Row
                ft.ResponsiveRow(
                    spacing=20,
                    controls=[
                        ft.Container(
                            col={"sm": 12, "md": 3},
                            bgcolor=BG_WHITE,
                            padding=15,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                spacing=5,
                                controls=[
                                    ft.Icon(ft.Icons.SCHOOL, color=PRIMARY_BLUE, size=32),
                                    ft.Text("3+", size=24, weight=ft.FontWeight.BOLD, color=PRIMARY_BLUE),
                                    ft.Text("Years of Study", size=12, color=TEXT_GREY),
                                ]
                            )
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 3},
                            bgcolor=BG_WHITE,
                            padding=15,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                spacing=5,
                                controls=[
                                    ft.Icon(ft.Icons.CODE, color=PRIMARY_BLUE, size=32),
                                    ft.Text("7+", size=24, weight=ft.FontWeight.BOLD, color=PRIMARY_BLUE),
                                    ft.Text("MATLAB Certifications", size=12, color=TEXT_GREY),
                                ]
                            )
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 3},
                            bgcolor=BG_WHITE,
                            padding=15,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                spacing=5,
                                controls=[
                                    ft.Icon(ft.Icons.WORK, color=PRIMARY_BLUE, size=32),
                                    ft.Text("10+", size=24, weight=ft.FontWeight.BOLD, color=PRIMARY_BLUE),
                                    ft.Text("Projects Completed", size=12, color=TEXT_GREY),
                                ]
                            )
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 3},
                            bgcolor=BG_WHITE,
                            padding=15,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                spacing=5,
                                controls=[
                                    ft.Icon(ft.Icons.GROUP, color=PRIMARY_BLUE, size=32),
                                    ft.Text("5+", size=24, weight=ft.FontWeight.BOLD, color=PRIMARY_BLUE),
                                    ft.Text("Team Projects", size=12, color=TEXT_GREY),
                                ]
                            )
                        ),
                    ]
                ),
                
                # Education Section
                ft.Container(
                    bgcolor=BG_WHITE,
                    padding=20,
                    border_radius=8,
                    border=get_uniform_border(1, BORDER_COLOR),
                    content=ft.Column(
                        spacing=10,
                        controls=[
                            ft.Row([
                                ft.Icon(ft.Icons.SCHOOL, color=PRIMARY_BLUE, size=24),
                                ft.Text("Education", size=18, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                            ]),
                            ft.Text("• Bachelor of Engineering in Mechanical Engineering", size=14, weight=ft.FontWeight.W_500, color=TEXT_GREY),
                            ft.Text("  University of Namibia (UNAM) | 2023 - Present", size=13, color=SUBTEXT_GREY),
                            ft.Text("• Relevant Coursework: Thermodynamics, Fluid Mechanics, Heat Transfer, Solid Mechanics, Machine Design, Control Systems, Materials Science, Manufacturing Processes", size=13, color=TEXT_GREY),
                        ]
                    )
                ),
                
                # Research Interests & Goals
                ft.ResponsiveRow(
                    spacing=20,
                    controls=[
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            bgcolor=BG_WHITE,
                            padding=20,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=10,
                                controls=[
                                    ft.Row([
                                        ft.Icon(ft.Icons.SCIENCE, color=PRIMARY_BLUE, size=24),
                                        ft.Text("Research Interests", size=16, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                                    ]),
                                    ft.Text("• Renewable Energy Systems & Sustainable Design", size=13, color=TEXT_GREY),
                                    ft.Text("• Computational Fluid Dynamics (CFD) Applications", size=13, color=TEXT_GREY),
                                    ft.Text("• Thermal System Optimization", size=13, color=TEXT_GREY),
                                    ft.Text("• Advanced Manufacturing Technologies", size=13, color=TEXT_GREY),
                                    ft.Text("• Robotics and Automation", size=13, color=TEXT_GREY),
                                ]
                            )
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            bgcolor=BG_WHITE,
                            padding=20,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=10,
                                controls=[
                                    ft.Row([
                                        ft.Icon(ft.Icons.FLAG, color=PRIMARY_BLUE, size=24),
                                        ft.Text("Career Goals", size=16, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                                    ]),
                                    ft.Text("• Become a Chartered Mechanical Engineer", size=13, color=TEXT_GREY),
                                    ft.Text("• Work in Energy Sector or Aerospace Industry", size=13, color=TEXT_GREY),
                                    ft.Text("• Pursue Master's in Thermal Engineering", size=13, color=TEXT_GREY),
                                    ft.Text("• Contribute to Sustainable Engineering Solutions", size=13, color=TEXT_GREY),
                                    ft.Text("• Lead R&D Projects in Mechanical Systems", size=13, color=TEXT_GREY),
                                ]
                            )
                        ),
                    ]
                ),
                
                # Technical Skills Highlight
                ft.Container(
                    bgcolor=BG_WHITE,
                    padding=20,
                    border_radius=8,
                    border=get_uniform_border(1, BORDER_COLOR),
                    content=ft.Column(
                        spacing=10,
                        controls=[
                            ft.Row([
                                ft.Icon(ft.Icons.SETTINGS, color=PRIMARY_BLUE, size=24),
                                ft.Text("Technical Skills Snapshot", size=18, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                            ]),
                            ft.ResponsiveRow(
                                spacing=10,
                                controls=[
                                    ft.Container(col={"sm": 12, "md": 4}, content=ft.Row([ft.Icon(ft.Icons.CHECK_CIRCLE, color=ACCENT_BLUE, size=16), ft.Text("MATLAB/Simulink", size=13, color=TEXT_GREY)])),
                                    ft.Container(col={"sm": 12, "md": 4}, content=ft.Row([ft.Icon(ft.Icons.CHECK_CIRCLE, color=ACCENT_BLUE, size=16), ft.Text("SolidWorks/AutoCAD", size=13, color=TEXT_GREY)])),
                                    ft.Container(col={"sm": 12, "md": 4}, content=ft.Row([ft.Icon(ft.Icons.CHECK_CIRCLE, color=ACCENT_BLUE, size=16), ft.Text("ANSYS/FEA", size=13, color=TEXT_GREY)])),
                                    ft.Container(col={"sm": 12, "md": 4}, content=ft.Row([ft.Icon(ft.Icons.CHECK_CIRCLE, color=ACCENT_BLUE, size=16), ft.Text("Python Programming", size=13, color=TEXT_GREY)])),
                                    ft.Container(col={"sm": 12, "md": 4}, content=ft.Row([ft.Icon(ft.Icons.CHECK_CIRCLE, color=ACCENT_BLUE, size=16), ft.Text("CFD Analysis", size=13, color=TEXT_GREY)])),
                                    ft.Container(col={"sm": 12, "md": 4}, content=ft.Row([ft.Icon(ft.Icons.CHECK_CIRCLE, color=ACCENT_BLUE, size=16), ft.Text("Project Management", size=13, color=TEXT_GREY)])),
                                ]
                            )
                        ]
                    )
                ),
                
                # Achievements & Awards
                ft.Container(
                    bgcolor=BG_WHITE,
                    padding=20,
                    border_radius=8,
                    border=get_uniform_border(1, BORDER_COLOR),
                    content=ft.Column(
                        spacing=10,
                        controls=[
                            ft.Row([
                                ft.Icon(ft.Icons.EMOJI_EVENTS, color=PRIMARY_BLUE, size=24),
                                ft.Text("Achievements & Awards", size=18, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                            ]),
                            ft.Text("• Completed 7+ MATLAB Certification Courses from MathWorks", size=13, color=TEXT_GREY),
                            ft.Text("• Dean's List Recognition for Academic Excellence (2024)", size=13, color=TEXT_GREY),
                            ft.Text("• Participant in National Engineering Design Competition", size=13, color=TEXT_GREY),
                            ft.Text("• Peer Tutor for Thermodynamics and Fluid Mechanics", size=13, color=TEXT_GREY),
                            ft.Text("• Member of Mechanical Engineering Student Society", size=13, color=TEXT_GREY),
                        ]
                    )
                ),
                
                # Download CV Button Row
                ft.Row(
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=20,
                    controls=[
                        ft.ElevatedButton(
                            "Download Full CV",
                            icon=ft.Icons.DOWNLOAD,
                            bgcolor=PRIMARY_BLUE,
                            color=BG_WHITE,
                            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=6)),
                        ),
                        ft.OutlinedButton(
                            "Contact Me",
                            icon=ft.Icons.EMAIL,
                            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=6)),
                            on_click=lambda e: navigate_to("contact"),
                        ),
                    ]
                ),
            ]
        ),
    )

    # 2. Skills Section
    skills_section = ft.Container(
        key="skills",
        bgcolor=SECTION_BLUE,
        padding=40,
        content=ft.Column([
            create_section_header("MECHANICAL ENGINEERING COMPETENCIES", "Core expertise across thermal systems, fluid dynamics, solid mechanics, and modern design tools."),
            ft.ResponsiveRow([
                ft.Column(col={"sm": 12, "md": 4}, spacing=10, controls=[
                    ft.Text("Thermal & Fluid Systems", weight=ft.FontWeight.BOLD, color=ACCENT_BLUE, size=16),
                    create_skill_chip("Thermodynamics", 0.90),
                    create_skill_chip("Fluid Mechanics", 0.88),
                    create_skill_chip("Heat Transfer", 0.85),
                    create_skill_chip("HVAC Systems", 0.82),
                ]),
                ft.Column(col={"sm": 12, "md": 4}, spacing=10, controls=[
                    ft.Text("Mechanical Design & Analysis", weight=ft.FontWeight.BOLD, color=ACCENT_BLUE, size=16),
                    create_skill_chip("Solid Mechanics", 0.89),
                    create_skill_chip("Machine Design", 0.86),
                    create_skill_chip("Finite Element Analysis (FEA)", 0.84),
                    create_skill_chip("CAD Modeling", 0.88),
                ]),
                ft.Column(col={"sm": 12, "md": 4}, spacing=10, controls=[
                    ft.Text("Computational & Digital Tools", weight=ft.FontWeight.BOLD, color=ACCENT_BLUE, size=16),
                    create_skill_chip("MATLAB/Simulink", 0.87),
                    create_skill_chip("ANSYS/CFD", 0.80),
                    create_skill_chip("SolidWorks/AutoCAD", 0.85),
                    create_skill_chip("Python for Engineering", 0.83),
                ]),
            ], spacing=20)
        ])
    )

    # 3. Individual Portfolio Reflection Section
    contribution_section = ft.Container(
        key="contribution",
        bgcolor=LIGHT_BG,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                create_section_header("INDIVIDUAL CONTRIBUTION PORTFOLIO", "Reflection, evidence, lessons learned, challenges, and showcase material."),
                ft.ResponsiveRow(
                    spacing=20,
                    run_spacing=20,
                    controls=[
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            content=create_info_card(
                                "Semester Project Contribution",
                                "I contributed to the engineering logic, documentation, and portfolio evidence for the group app, with emphasis on making technical work traceable for Mechanical Engineering modules.",
                                ft.Icons.ENGINEERING,
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            content=create_info_card(
                                "Evidence of Work",
                                "This portfolio includes MATLAB certificate screenshots, implementation notes, code snippets, design/documentation, GitHub logs, and technical explanations for assessment verification.",
                                ft.Icons.FACT_CHECK,
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            content=create_info_card(
                                "What I Learned",
                                "Enhanced my ability to translate mechanical engineering calculations into software requirements, document individual progress in team projects, and present technical concepts clearly.",
                                ft.Icons.LIGHTBULB,
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            content=create_info_card(
                                "Challenges Addressed",
                                "The main challenge was proving individual contribution in a large team project. I addressed this by maintaining weekly logs, GitHub evidence, screenshots, and an impact narrative.",
                                ft.Icons.TROUBLESHOOT,
                            ),
                        ),
                    ],
                ),
                ft.Container(
                    bgcolor=LIGHT_BG,
                    padding=20,
                    border_radius=8,
                    border=get_uniform_border(1, BORDER_COLOR),
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Column([
                                ft.Text("Individual Contribution Video", size=18, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                                ft.Text("Watch the final showcase recording of my individual contribution to the group project.", color=TEXT_GREY, size=13),
                            ]),
                            ft.TextButton("Watch Video", icon=ft.Icons.VIDEO_LIBRARY, url="https://drive.google.com/drive/folders/1m2OSdE8WwZKpmWNR-2WS2pAwwpySQRk1?usp=sharing", style=ft.ButtonStyle(color=ACCENT_BLUE)),
                        ],
                    ),
                ),
            ],
        ),
    )

    # 4. Project Timeline Section
    timeline_section = ft.Container(
        key="timeline",
        bgcolor=LIGHT_BG,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                create_section_header("PROJECT TIMELINE", "Weekly log of my specific contributions to the semester group project."),
                ft.Container(
                    bgcolor=BG_WHITE,
                    padding=25,
                    border_radius=10,
                    border=get_uniform_border(1, BORDER_COLOR),
                    content=ft.Column(
                        spacing=15,
                        controls=[
                            ft.Text("Week 01 - Requirements and Role Definition", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                            ft.Text("Reviewed the semester brief, mapped Mechanical Engineering module requirements, and documented the calculations and components I would support.", color=TEXT_GREY),
                            ft.Divider(color=BORDER_COLOR),
                            ft.Text("Week 02 - MATLAB and Engineering Logic", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                            ft.Text("Completed MathWorks courses, converted mechanical calculation requirements into MATLAB formulas, and verified units for thermodynamics and fluid mechanics problems.", color=TEXT_GREY),
                            ft.Divider(color=BORDER_COLOR),
                            ft.Text("Week 03 - Feature Implementation", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                            ft.Text("Built UI components for module evidence, technical explanations, and engineering outputs traceable to group requirements.", color=TEXT_GREY),
                            ft.Divider(color=BORDER_COLOR),
                            ft.Text("Week 04 - Review, Documentation, and Showcase Prep", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                            ft.Text("Captured screenshots, wrote contribution notes, prepared GitHub evidence, and aligned the portfolio video for the final showcase.", color=TEXT_GREY),
                        ],
                    ),
                ),
            ],
        ),
    )

    # 5. Mechanical Engineering Projects Section
    project_section = ft.Container(
        key="projects",
        bgcolor=BG_WHITE,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                create_section_header("MECHANICAL ENGINEERING PROJECTS", "Advanced analytical tools for thermal systems, fluid dynamics, and mechanical design."),
                ft.ResponsiveRow(
                    spacing=20,
                    run_spacing=20,
                    controls=[
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            bgcolor=CARD_BG,
                            padding=25,
                            border_radius=10,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Text("1. Thermodynamic Cycle Analyzer", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                    ft.Text("MATLAB-based tool for analyzing thermodynamic cycles including Otto, Diesel, Brayton, and Rankine cycles with efficiency calculations and T-s diagram generation.", color=TEXT_GREY, size=14),
                                    ft.Container(
                                        bgcolor=LIGHT_BG,
                                        padding=12,
                                        border_radius=6,
                                        content=ft.Column([
                                            ft.Text("THERMODYNAMIC EQUATIONS IMPLEMENTED:", size=11, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                                            ft.Text("• Otto Cycle Efficiency: η = 1 - 1/(r^(γ-1))", size=12, font_family="monospace", color=ACCENT_BLUE),
                                            ft.Text("• Brayton Cycle: η = 1 - T1/T4 = 1 - 1/rp^((γ-1)/γ)", size=12, font_family="monospace", color=ACCENT_BLUE),
                                            ft.Text("• Rankine Efficiency: η = (h1 - h2)/(h1 - h4)", size=12, font_family="monospace", color=ACCENT_BLUE),
                                            ft.Text("• Carnot Efficiency: η_max = 1 - T_cold/T_hot", size=12, font_family="monospace", color=ACCENT_BLUE),
                                        ])
                                    ),
                                    ft.Text("Helps engineers evaluate power plant performance, optimize cycle parameters, and select appropriate working fluids for thermal systems.", color=TEXT_GREY, size=12),
                                    ft.Row([
                                        ft.Container(content=ft.Text("MATLAB", size=11, color=BG_WHITE), bgcolor=PRIMARY_BLUE, padding=5, border_radius=4),
                                        ft.Container(content=ft.Text("Thermodynamics", size=11, color=DEEP_NAVY), bgcolor=LIGHT_BG, padding=5, border_radius=4),
                                    ])
                                ],
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            bgcolor=CARD_BG,
                            padding=25,
                            border_radius=10,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Text("2. CFD Pipe Flow Simulator", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                    ft.Text("Computational fluid dynamics tool for analyzing laminar and turbulent flow in pipes, including pressure drop calculations, velocity profiles, and friction factor determination.", color=TEXT_GREY, size=14),
                                    ft.Container(
                                        bgcolor=LIGHT_BG,
                                        padding=12,
                                        border_radius=6,
                                        content=ft.Column([
                                            ft.Text("FLUID MECHANICS CORE EQUATIONS:", size=11, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                                            ft.Text("• Reynolds Number: Re = ρvD/μ", size=12, font_family="monospace", color=ACCENT_BLUE),
                                            ft.Text("• Darcy-Weisbach: ΔP = f × (L/D) × (ρv²/2)", size=12, font_family="monospace", color=ACCENT_BLUE),
                                            ft.Text("• Hagen-Poiseuille (Laminar): ΔP = 128μLQ/πD⁴", size=12, font_family="monospace", color=ACCENT_BLUE),
                                            ft.Text("• Colebrook Equation: 1/√f = -2 log(ε/3.7D + 2.51/Re√f)", size=12, font_family="monospace", color=ACCENT_BLUE),
                                        ])
                                    ),
                                    ft.Text("Enables engineers to design piping systems, select pumps, and optimize flow networks for industrial applications.", color=TEXT_GREY, size=12),
                                    ft.Row([
                                        ft.Container(content=ft.Text("MATLAB/CFD", size=11, color=BG_WHITE), bgcolor=PRIMARY_BLUE, padding=5, border_radius=4),
                                        ft.Container(content=ft.Text("Fluid Mechanics", size=11, color=DEEP_NAVY), bgcolor=LIGHT_BG, padding=5, border_radius=4),
                                    ])
                                ],
                            ),
                        ),
                    ],
                ),
            ],
        ),
    )

    # 6. Technical Blog Section - WITH VIDEO
    blog_section = ft.Container(
        key="blog",
        bgcolor=LIGHT_BG,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                create_section_header("TECHNICAL BLOG: MECHANICAL ENGINEERING INSIGHTS", "Written technical explanations with video showcase."),
                ft.ResponsiveRow(
                    spacing=20,
                    run_spacing=20,
                    controls=[
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            bgcolor=BG_WHITE,
                            padding=22,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Text("Heat Exchanger Design & Analysis", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                    ft.Text("Understanding LMTD and effectiveness-NTU methods for designing efficient heat exchangers in HVAC and industrial processes.", color=TEXT_GREY, size=13),
                                    ft.Container(
                                        bgcolor=LIGHT_BG,
                                        padding=14,
                                        border_radius=6,
                                        content=ft.Text("Q = U × A × ΔT_lm   |   ε = Q_actual/Q_max", font_family="monospace", size=14, color=PRIMARY_BLUE),
                                    ),
                                    ft.Text("Where Q is heat transfer rate, U is overall heat transfer coefficient, A is area, and ΔT_lm is log mean temperature difference.", color=TEXT_GREY, size=13),
                                    ft.TextButton("Watch Tutorial Video", icon=ft.Icons.PLAY_CIRCLE, url="https://example.com/heat-exchanger-video", style=ft.ButtonStyle(color=ACCENT_BLUE)),
                                ],
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            bgcolor=BG_WHITE,
                            padding=22,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Text("Stress Analysis in Machine Components", size=18, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                                    ft.Text("Applying finite element analysis to predict failure points and optimize designs for safety and performance.", color=TEXT_GREY, size=13),
                                    ft.Container(
                                        bgcolor=LIGHT_BG,
                                        padding=14,
                                        border_radius=6,
                                        content=ft.Text("σ = F/A   |   ε = ΔL/L   |   τ_max = σ_yield/2", font_family="monospace", size=14, color=PRIMARY_BLUE),
                                    ),
                                    ft.Text("Understanding stress-strain relationships ensures reliable mechanical component design under various loading conditions.", color=TEXT_GREY, size=13),
                                    ft.TextButton("Watch Tutorial Video", icon=ft.Icons.PLAY_CIRCLE, url="https://example.com/stress-analysis-video", style=ft.ButtonStyle(color=ACCENT_BLUE)),
                                ],
                            ),
                        ),
                    ],
                ),
                
                # Video Showcase Section
                ft.Container(
                    bgcolor=BG_WHITE,
                    padding=25,
                    border_radius=10,
                    border=get_uniform_border(1, BORDER_COLOR),
                    content=ft.Column(
                        spacing=15,
                        controls=[
                            ft.Row([
                                ft.Icon(ft.Icons.VIDEO_LIBRARY, color=PRIMARY_BLUE, size=32),
                                ft.Text("Project Showcase Video", size=20, weight=ft.FontWeight.BOLD, color=ACCENT_BLUE),
                            ]),
                            ft.Divider(color=BORDER_COLOR),
                            ft.Container(
                                height=400,
                                width=None,
                                bgcolor="#000000",
                                border_radius=8,
                                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                                content=ftv.Video(
                                    expand=True,
                                    playlist=[ftv.VideoMedia("/video/video.mp4")],
                                    playlist_mode=ftv.PlaylistMode.LOOP,
                                    fill_color=PRIMARY_BLUE,
                                    aspect_ratio=16/9,
                                    volume=100,
                                    autoplay=False,
                                    show_controls=True,
                                    filter_quality=ft.FilterQuality.HIGH,
                                    muted=False,
                                    wakelock=True,
                                ),
                            ),
                            ft.Text(
                                "Watch this video to see my individual contribution to the group project, including key features, technical challenges, and team collaboration highlights.",
                                size=13,
                                color=TEXT_GREY,
                                italic=True,
                                text_align=ft.TextAlign.CENTER,
                            ),
                        ],
                    ),
                ),
            ],
        ),
    )

    # 7. Experience / Leadership Section
    leadership_section = ft.Container(
        key="experience",
        bgcolor=LIGHT_BG,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                create_section_header("MECHANICAL ENGINEERING LEADERSHIP & EXPERIENCE", "Active contributions to engineering community and practical industry exposure."),
                ft.Text("Bridging academic mechanical engineering theory with practical industry applications while mentoring aspiring engineers.", size=15, color=TEXT_GREY),
                ft.ResponsiveRow(
                    spacing=20,
                    controls=[
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            bgcolor=BG_WHITE,
                            padding=20,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column([
                                ft.Icon(ft.Icons.GROUP, color=PRIMARY_BLUE, size=28),
                                ft.Text("Mechanical Engineering Society", size=16, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                                ft.Text("Active member contributing to workshops, industry guest lectures, and technical seminars on emerging mechanical technologies.", color=TEXT_GREY, size=13),
                            ])
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            bgcolor=BG_WHITE,
                            padding=20,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column([
                                ft.Icon(ft.Icons.SETTINGS, color=PRIMARY_BLUE, size=28),
                                ft.Text("Engineering Internship", size=16, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                                ft.Text("Hands-on experience with mechanical systems maintenance, CAD design, and process optimization in industrial settings.", color=TEXT_GREY, size=13),
                            ])
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            bgcolor=BG_WHITE,
                            padding=20,
                            border_radius=8,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column([
                                ft.Icon(ft.Icons.SCHOOL, color=PRIMARY_BLUE, size=28),
                                ft.Text("Peer Tutoring", size=16, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                                ft.Text("Providing guidance in thermodynamics, fluid mechanics, and MATLAB to fellow engineering students.", color=TEXT_GREY, size=13),
                            ])
                        ),
                    ]
                )
            ]
        )
    )

    # 8. MATLAB Achievement Hub Section
    certificate_data = [
        {"title": "MATLAB Onramp", "file": "MATLAB Onramp.jpg"},
        {"title": "Simulink Onramp", "file": "Simulink Onramp_page-0001.jpg"},
        {"title": "Calculations with Vectors and Matrices", "file": "Calculations with Vectors and Matrices.jpg"},
        {"title": "Dates and Times", "file": "Dates and Times.jpg"},
        {"title": "Explore Data with MATLAB Plots", "file": "Explore Data with MATLAB Plots.jpg"},
        {"title": "Finite Element Analysis", "file": "Finite Element Analysis_page-0001.jpg"},
        {"title": "Make and Manipulate Matrices", "file": "Make and Manipulate Matrices.jpg"},
    ]

    cert_cards = []
    for cert in certificate_data:
        img_control = ft.Image(
            src=f"/images/{cert['file']}",
            height=150,
            fit="contain", 
            scale=1.0,
            animate_scale=ft.Animation(400, ft.AnimationCurve.EASE_OUT),
        )

        card_design = ft.Container(
            bgcolor=DARK_CARD_BG,
            padding=15,
            border_radius=10,
            border=get_uniform_border(1, ACCENT_BLUE),
            on_click=lambda e, title=cert["title"], file=cert["file"]: open_certificate_zoom(title, file),
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                controls=[
                    ft.Container(
                        height=150,
                        width=320,
                        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                        border_radius=6,
                        bgcolor=BG_WHITE,
                        alignment=ft.Alignment(0, 0),
                        content=img_control,
                    ),
                    ft.Container(height=6),
                    ft.Text(cert["title"], weight=ft.FontWeight.BOLD, color=DARK_TEXT_WHITE, text_align=ft.TextAlign.CENTER, size=13, max_lines=2, overflow=ft.TextOverflow.ELLIPSIS),
                    ft.Text("Click to zoom", color=CERT_HINT, size=11, text_align=ft.TextAlign.CENTER),
                ],
            ),
        )

        hover_stack = ft.Stack(
            height=230,
            controls=[
                ft.Container(top=10, left=0, right=0, animate_position=ft.Animation(300, ft.AnimationCurve.EASE_OUT), content=card_design)
            ]
        )

        def make_hover_handler(stack_wrapper, target_img):
            inner_move_container = stack_wrapper.controls[0]
            def handle_hover(e):
                if e.data == "true":
                    inner_move_container.top = 0  
                    inner_move_container.shadow = ft.BoxShadow(blur_radius=12, color=ACCENT_BLUE)
                    target_img.scale = 1.05  
                else:
                    inner_move_container.top = 10  
                    inner_move_container.shadow = None
                    target_img.scale = 1.0
                inner_move_container.update()
                target_img.update()
            return handle_hover

        card_design.on_hover = make_hover_handler(hover_stack, img_control)
        cert_cards.append(ft.Container(col={"sm": 12, "md": 4}, content=hover_stack))

    certification_section = ft.Container(
        key="certificates",
        bgcolor=SECTION_DEEP,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                create_section_header("MATLAB & SIMULINK CERTIFICATIONS", "Proof of completion for self-paced courses from MathWorks Learning Center."),
                ft.Text("Click any certificate to zoom in and inspect the completion proof clearly.", size=13, color=SUBTEXT_GREY),
                ft.ResponsiveRow(spacing=20, run_spacing=10, controls=cert_cards),
            ],
        ),
    )

    # 9. GitHub Evidence & Documentation Section
    github_section = ft.Container(
        key="github",
        bgcolor=LIGHT_BG,
        padding=40,
        content=ft.Column(
            spacing=20,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Column([
                            ft.Text("GITHUB EVIDENCE & DOCUMENTATION", size=28, weight=ft.FontWeight.BOLD, color=PRIMARY_BLUE),
                            ft.Text("Verifiable individual contribution records for a 20-member semester project team.", size=15, color=TEXT_GREY),
                        ]),
                        ft.IconButton(icon=ft.Icons.CODE, icon_color=PRIMARY_BLUE, tooltip="GitHub Evidence")
                    ]
                ),
                ft.ResponsiveRow(
                    spacing=20,
                    run_spacing=20,
                    controls=[
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            content=create_info_card(
                                "Commit History",
                                "Screenshots showing commits authored by Nderura Herunga in the main repository, including dates, messages, and linked files.",
                                ft.Icons.COMMIT,
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            content=create_info_card(
                                "Pull Request Logs",
                                "Documentation of proposed features, reviews performed, comments resolved, and merges completed during the semester project.",
                                ft.Icons.MERGE,
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            content=create_info_card(
                                "Impact Summary",
                                "My code and documentation improved traceability of mechanical calculations and explained how engineering module outputs solve real-world problems.",
                                ft.Icons.INSIGHTS,
                            ),
                        ),
                    ],
                ),
                ft.ResponsiveRow(
                    spacing=20,
                    run_spacing=20,
                    controls=[
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            bgcolor=BG_WHITE,
                            padding=20,
                            border_radius=10,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Row([ft.Icon(ft.Icons.FOLDER_SPECIAL, color=PRIMARY_BLUE), ft.Text("Thermodynamic-Cycle-Analyzer", size=16, weight=ft.FontWeight.BOLD, color=DEEP_NAVY)]),
                                    ft.Text("MATLAB-based thermodynamic cycle analysis tool with efficiency calculations and T-s diagram generation for power plant evaluation.", size=13, color=TEXT_GREY),
                                    ft.Row(wrap=True, spacing=5, controls=[
                                        ft.Container(content=ft.Text("MATLAB", size=10, color=BG_WHITE), bgcolor=PRIMARY_BLUE, padding=4, border_radius=4),
                                        ft.Container(content=ft.Text("Thermodynamics", size=10, color=DEEP_NAVY), bgcolor=LIGHT_BG, padding=4, border_radius=4),
                                        ft.Container(content=ft.Text("Plotting", size=10, color=DEEP_NAVY), bgcolor=LIGHT_BG, padding=4, border_radius=4),
                                    ]),
                                    ft.Divider(color=BORDER_COLOR),
                                    ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN, controls=[
                                        ft.Text("Active Development", size=11, color=SUBTEXT_GREY),
                                        ft.TextButton("View Repository", style=ft.ButtonStyle(color=ACCENT_BLUE))
                                    ])
                                ]
                            )
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 6},
                            bgcolor=BG_WHITE,
                            padding=20,
                            border_radius=10,
                            border=get_uniform_border(1, BORDER_COLOR),
                            content=ft.Column(
                                spacing=12,
                                controls=[
                                    ft.Row([ft.Icon(ft.Icons.FOLDER, color=PRIMARY_BLUE), ft.Text("CFD-Pipe-Flow-Simulator", size=16, weight=ft.FontWeight.BOLD, color=DEEP_NAVY)]),
                                    ft.Text("Fluid flow analysis tool for calculating pressure drops, friction factors, and velocity profiles in pipe systems.", size=13, color=TEXT_GREY),
                                    ft.Row(wrap=True, spacing=5, controls=[
                                        ft.Container(content=ft.Text("MATLAB/CFD", size=10, color=BG_WHITE), bgcolor=PRIMARY_BLUE, padding=4, border_radius=4),
                                        ft.Container(content=ft.Text("Fluid Mechanics", size=10, color=DEEP_NAVY), bgcolor=LIGHT_BG, padding=4, border_radius=4),
                                    ]),
                                    ft.Divider(color=BORDER_COLOR),
                                    ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN, controls=[
                                        ft.Text("Stable Release", size=11, color=SUBTEXT_GREY),
                                        ft.TextButton("View Repository", style=ft.ButtonStyle(color=ACCENT_BLUE))
                                    ])
                                ]
                            )
                        ),
                    ],
                ),
            ],
        ),
    )

    # 10. Contact Section Form Setup
    name_field = ft.TextField(label="Your Full Name", border_color=PRIMARY_BLUE, focused_border_color=ACCENT_BLUE)
    email_field = ft.TextField(label="Email Address", border_color=PRIMARY_BLUE, focused_border_color=ACCENT_BLUE)
    message_field = ft.TextField(label="Project Details / Inquiry Message", multiline=True, min_lines=4, border_color=PRIMARY_BLUE, focused_border_color=ACCENT_BLUE)

    def handle_submit_message(e):
        if not name_field.value or not email_field.value:
            page.show_snack_bar(ft.SnackBar(content=ft.Text("Please fill out your Name and Email fields before submitting."), bgcolor=ACCENT_BLUE))
        else:
            page.show_snack_bar(ft.SnackBar(content=ft.Text(f"Thank you {name_field.value}! Your message was compiled and sent successfully."), bgcolor=PRIMARY_BLUE))
            name_field.value = ""
            email_field.value = ""
            message_field.value = ""
            page.update()

    contact_section = ft.Container(
        key="contact",
        bgcolor=BG_WHITE,
        padding=40,
        content=ft.Column([
            create_section_header("GET IN TOUCH", "Collaborate on mechanical engineering projects, research, or industry opportunities."),
            ft.ResponsiveRow(
                spacing=30,
                controls=[
                    ft.Column(
                        col={"sm": 12, "md": 5},
                        spacing=15,
                        controls=[
                            ft.Text("Available for mechanical engineering consultation, thermal system design, CFD analysis, and research collaborations.", color=TEXT_GREY, size=15),
                            ft.Container(height=10),
                            ft.Row([ft.Icon(ft.Icons.LOCATION_ON, color=PRIMARY_BLUE), ft.Text("Ongwediva, Namibia (Engineering Campus)", color=DEEP_NAVY, weight=ft.FontWeight.W_500)]),
                            ft.Row([ft.Icon(ft.Icons.EMAIL, color=PRIMARY_BLUE), ft.Text("nderurahitjitevi@gmail.com", color=DEEP_NAVY, weight=ft.FontWeight.W_500)]),
                            ft.Row([ft.Icon(ft.Icons.PHONE, color=PRIMARY_BLUE), ft.Text("+264 81 652 4527", color=DEEP_NAVY, weight=ft.FontWeight.W_500)]),
                        ]
                    ),
                    ft.Container(
                        col={"sm": 12, "md": 7},
                        bgcolor=CARD_BG,
                        padding=30,
                        border_radius=12,
                        border=get_uniform_border(1, BORDER_COLOR),
                        content=ft.Column(
                            spacing=15,
                            controls=[
                                ft.Text("Send a Message Directly", size=16, weight=ft.FontWeight.BOLD, color=DEEP_NAVY),
                                name_field, email_field, message_field,
                                ft.Container(height=5),
                                ft.ElevatedButton("Submit Message", icon=ft.Icons.SEND, bgcolor=PRIMARY_BLUE, color=BG_WHITE, on_click=handle_submit_message, style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=6)))
                            ]
                        )
                    )
                ]
            )
        ])
    )

    portfolio_pages = {
        "overview": hero_section,
        "skills": skills_section,
        "contribution": contribution_section,
        "timeline": timeline_section,
        "projects": project_section,
        "blog": blog_section,
        "experience": leadership_section,
        "certificates": certification_section,
        "github": github_section,
        "contact": contact_section,
    }

    page_switcher = ft.AnimatedSwitcher(
        content=build_page_view(hero_section, "overview"),
        duration=220,
        reverse_duration=160,
        switch_in_curve=ft.AnimationCurve.EASE_OUT,
        switch_out_curve=ft.AnimationCurve.EASE_IN,
        transition=ft.AnimatedSwitcherTransition.FADE,
        expand=True,
    )

    def make_nav_button(label, page_key):
        button = ft.TextButton(
            label,
            style=ft.ButtonStyle(
                color=BG_WHITE if page_key == current_page_key["value"] else NAV_INACTIVE,
                overlay_color=OVERLAY_BLUE,
            ),
            on_click=lambda e, target=page_key: navigate_to(target),
        )
        nav_buttons[page_key] = button
        return button

    # =========================================================
    # STICKY NAVBAR PANEL (Pinned permanently to top layer)
    # =========================================================
    header_navbar = ft.Container(
        bgcolor=PRIMARY_BLUE,
        padding=ft.Padding(40, 15, 40, 15),
        border=ft.Border(bottom=ft.BorderSide(1, ACCENT_BLUE)),
        shadow=ft.BoxShadow(blur_radius=10, color=SHADOW_BLUE, offset=ft.Offset(0, 2)),
        content=ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Row([
                    ft.Container(width=12, height=12, bgcolor=BG_WHITE, border_radius=6),
                    ft.Text("NDERURA HERUNGA", weight=ft.FontWeight.BOLD, size=16, color=BG_WHITE, style=ft.TextStyle(letter_spacing=1.1))
                ], spacing=10),
                ft.Row([
                    make_nav_button("Overview", "overview"),
                    make_nav_button("Skills", "skills"),
                    make_nav_button("Portfolio", "contribution"),
                    make_nav_button("Timeline", "timeline"),
                    make_nav_button("Projects", "projects"),
                    make_nav_button("Blog", "blog"),
                    make_nav_button("Experience", "experience"),
                    make_nav_button("MATLAB Hub", "certificates"),
                    make_nav_button("GitHub", "github"),
                    make_nav_button("Contact", "contact"),
                ], spacing=10, wrap=True)
            ]
        )
    )

    # =========================================================
    # RENDER DIRECT TO MAIN PAGE WINDOW
    # =========================================================
    page.add(
        ft.Column(
            expand=True,
            spacing=0,
            controls=[
                header_navbar,
                page_switcher
            ]
        )
    )

# =========================================================
# MAIN ENTRY POINT - READY FOR FLET DEPLOYMENT
# =========================================================
if __name__ == "__main__":
    # Get port from environment variable for cloud deployment (Render, Fly.io, etc.)
    port = int(os.environ.get("PORT", 8551))
    
    ft.run(
        main,
        host="0.0.0.0",  # Required for cloud deployment
        port=port,
        assets_dir="assets",
    )