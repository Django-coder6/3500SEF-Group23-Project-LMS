"""Generate the three report figures with Pillow.

The figures are deliberately source-controlled as a script as well as PNGs so
the report can be rebuilt without a design tool.  Run with:

    python scripts/make_report_figures.py
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs" / "07-report" / "figures"
OUT.mkdir(parents=True, exist_ok=True)

FONT_REG = "C:/Windows/Fonts/segoeui.ttf"
FONT_BOLD = "C:/Windows/Fonts/segoeuib.ttf"
FONT_ITALIC = "C:/Windows/Fonts/segoeuii.ttf"

INK = "#1F2A44"
TEAL = "#0F766E"
BLUE = "#2563EB"
AMBER = "#B45309"
RED = "#B91C1C"
GREY = "#6B7280"
LINE = "#CBD5E1"
PALE_BLUE = "#EFF6FF"
PALE_TEAL = "#ECFDF5"
PALE_AMBER = "#FFFBEB"
PALE_GREY = "#F8FAFC"
WHITE = "#FFFFFF"


def font(size: int, bold: bool = False, italic: bool = False) -> ImageFont.FreeTypeFont:
    path = FONT_BOLD if bold else FONT_ITALIC if italic else FONT_REG
    return ImageFont.truetype(path, size)


def text(draw: ImageDraw.ImageDraw, xy: tuple[int, int], value: str, size: int = 22,
         color: str = INK, bold: bool = False, italic: bool = False,
         anchor: str = "la", max_width: int | None = None) -> int:
    f = font(size, bold, italic)
    x, y = xy
    for paragraph in value.split("\n"):
        if max_width is None:
            draw.text((x, y), paragraph, font=f, fill=color, anchor=anchor)
            y += int(size * 1.35)
            continue

        words = paragraph.split()
        lines: list[str] = []
        current = ""
        for word in words:
            candidate = f"{current} {word}".strip()
            if draw.textlength(candidate, font=f) <= max_width:
                current = candidate
            else:
                if current:
                    lines.append(current)
                current = word
        if current:
            lines.append(current)

        for line in lines:
            draw.text((x, y), line, font=f, fill=color, anchor=anchor)
            y += int(size * 1.35)
    return y


def box(draw: ImageDraw.ImageDraw, xy: tuple[int, int, int, int], fill: str,
        outline: str = LINE, radius: int = 18, width: int = 2) -> None:
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def arrow(draw: ImageDraw.ImageDraw, start: tuple[int, int], end: tuple[int, int],
          color: str = GREY, width: int = 4, head: int = 14) -> None:
    draw.line([start, end], fill=color, width=width)
    x1, y1 = start
    x2, y2 = end
    dx, dy = x2 - x1, y2 - y1
    length = max((dx * dx + dy * dy) ** 0.5, 1)
    ux, uy = dx / length, dy / length
    px, py = -uy, ux
    p1 = (x2 - ux * head + px * head * 0.55, y2 - uy * head + py * head * 0.55)
    p2 = (x2 - ux * head - px * head * 0.55, y2 - uy * head - py * head * 0.55)
    draw.polygon([end, p1, p2], fill=color)


def title(draw: ImageDraw.ImageDraw, value: str, subtitle: str | None = None) -> None:
    draw.text((80, 42), value, font=font(42, True), fill=INK)
    if subtitle:
        draw.text((80, 98), subtitle, font=font(21), fill=GREY)


def footer(draw: ImageDraw.ImageDraw, width: int, height: int, value: str) -> None:
    draw.line([(80, height - 58), (width - 80, height - 58)], fill=LINE, width=1)
    draw.text((80, height - 44), value, font=font(15), fill=GREY)


def figure_process() -> None:
    w, h = 1800, 760
    img = Image.new("RGB", (w, h), WHITE)
    d = ImageDraw.Draw(img)
    title(d, "Hybrid process: plan-driven spine, incremental delivery",
          "Five sprints in eight weeks. The baseline is fixed at the end of Sprint 1; each later sprint ends in a demonstrable increment.")

    # The two tracks
    d.text((80, 150), "PLAN-DRIVEN SPINE  |  WBS + owners + change log + RTM + baseline at the end of Sprint 1",
           font=font(20, True), fill=BLUE)
    d.text((80, 660), "INCREMENTAL LOOP  |  demo -> review -> retrospective -> next increment",
           font=font(20, True), fill=TEAL)

    track_y = 320
    d.line([(110, track_y), (1690, track_y)], fill=LINE, width=10)

    sprints = [
        ("Sprint 0", "Week 1", "Topic, repo,\nuser research", "v0.0.1", PALE_BLUE, BLUE),
        ("Sprint 1", "Week 2", "Requirements +\ndesign baseline", "v0.1.0", PALE_BLUE, BLUE),
        ("Sprint 2", "Weeks 3-4", "Intake, shelving,\npickup slice", "v0.2.0", PALE_TEAL, TEAL),
        ("Sprint 3", "Weeks 5-6", "Progress review,\nP0 reachability fixes", "review", PALE_AMBER, AMBER),
        ("Sprint 4", "Weeks 7-8", "Test pass, report,\npresentation, logbooks", "final", PALE_AMBER, AMBER),
    ]
    xs = [260, 590, 920, 1250, 1580]
    for x, (name, weeks, goal, tag, fill, accent) in zip(xs, sprints):
        # node
        d.ellipse((x - 22, track_y - 22, x + 22, track_y + 22), fill=accent, outline=WHITE, width=4)
        d.text((x, 248), name, font=font(27, True), fill=INK, anchor="ma")
        d.text((x, 283), weeks, font=font(19), fill=GREY, anchor="ma")
        box(d, (x - 155, 365, x + 155, 485), fill, outline=accent, radius=16, width=2)
        text(d, (x, 388), goal, size=20, color=INK, anchor="ma", max_width=270)
        d.text((x, 515), tag, font=font(19, True), fill=accent, anchor="ma")

    # Loop callouts
    # The loop is stated as a single line under the timeline so it cannot
    # collide with the sprint boxes.

    footer(d, w, h, "Source: docs/05-management/process-model.md, PLAN.md, CHANGELOG.md. Baseline: develop 3321f04.")
    img.save(OUT / "fig1-process.png", quality=95)


def figure_architecture() -> None:
    w, h = 1800, 1100
    img = Image.new("RGB", (w, h), WHITE)
    d = ImageDraw.Draw(img)
    title(d, "Runtime architecture: one transaction boundary around the handover",
          "The deployed slice. The browser and Nginx are stateless; the Spring service owns transactions and audit; PostgreSQL owns the invariants.")

    # Actors
    d.text((80, 175), "ACTORS", font=font(16, True), fill=GREY)
    actors = ["Resident", "Staff", "Owner", "Admin"]
    for i, actor in enumerate(actors):
        y = 210 + i * 82
        box(d, (80, y, 270, y + 58), PALE_GREY, outline=LINE, radius=12, width=1)
        d.text((175, y + 29), actor, font=font(20, True), fill=INK, anchor="mm")

    # Browser
    box(d, (350, 200, 650, 500), PALE_BLUE, outline=BLUE, radius=22, width=3)
    d.text((370, 222), "Browser", font=font(25, True), fill=BLUE)
    text(d, (370, 265), "Vue 3 SPA\nVue Router + Pinia\nAxios client", size=20, color=INK, max_width=250)
    d.text((370, 420), "Role guard + 403/404", font=font(17), fill=GREY)
    for i in range(4):
        y = 239 + i * 82
        arrow(d, (272, y), (346, y), color=GREY, width=3, head=10)

    # Nginx
    box(d, (720, 235, 970, 465), PALE_GREY, outline=GREY, radius=20, width=2)
    d.text((845, 260), "Nginx", font=font(25, True), fill=INK, anchor="ma")
    text(d, (845, 305), "static SPA\n/api proxy\n:80", size=20, color=INK, anchor="ma", max_width=210)
    arrow(d, (652, 350), (716, 350), color=BLUE, width=4)

    # Spring container
    box(d, (1050, 170, 1560, 820), PALE_TEAL, outline=TEAL, radius=24, width=3)
    d.text((1075, 192), "Spring Boot service", font=font(27, True), fill=TEAL)
    d.text((1075, 230), "single deployable, layered", font=font(18), fill=GREY)

    layers = [
        ("Security / JWT", "stateless authentication; role rules", 270),
        ("Controllers", "HTTP + validation + DTO mapping", 362),
        ("Services", "business rules; @Transactional", 454),
        ("Repositories", "Spring Data JPA; point-scoped queries", 546),
    ]
    for label, note, y in layers:
        box(d, (1075, y, 1535, y + 78), WHITE, outline=TEAL, radius=12, width=2)
        d.text((1095, y + 14), label, font=font(20, True), fill=INK)
        d.text((1095, y + 44), note, font=font(15), fill=GREY)

    # Audit aspect side box
    box(d, (1075, 638, 1535, 716), PALE_AMBER, outline=AMBER, radius=14, width=2)
    d.text((1095, 650), "Audit aspect", font=font(20, True), fill=AMBER)
    d.text((1095, 680), "actor from session; before/after; phone masking", font=font(15), fill=INK)

    # The transaction boundary is a labelled band, not a border that crosses
    # the layer text.
    box(d, (1075, 730, 1535, 768), PALE_TEAL, outline=TEAL, radius=12, width=1)
    d.text((1305, 749), "one transaction: parcel + location + code + handover + audit",
           font=font(15, True), fill=TEAL, anchor="mm")

    # DB
    box(d, (1050, 850, 1560, 960), "#F0FDF4", outline=TEAL, radius=18, width=3)
    d.text((1075, 868), "PostgreSQL 16", font=font(23, True), fill=TEAL)
    text(d, (1075, 900), "9 tables, 18 FKs, partial unique index,\noptimistic version", size=16, color=INK, max_width=450)
    arrow(d, (1305, 782), (1305, 846), color=TEAL, width=4)

    # Flyway side
    box(d, (1600, 235, 1740, 365), PALE_GREY, outline=LINE, radius=14, width=2)
    d.text((1670, 255), "Flyway", font=font(20, True), fill=INK, anchor="ma")
    text(d, (1670, 290), "V1-V4\nversioned\nschema", size=16, color=GREY, anchor="ma", max_width=120)
    arrow(d, (1562, 300), (1596, 300), color=GREY, width=3, head=10)

    # Compose
    box(d, (1600, 410, 1740, 540), PALE_GREY, outline=LINE, radius=14, width=2)
    d.text((1670, 430), "Compose", font=font(20, True), fill=INK, anchor="ma")
    text(d, (1670, 465), "frontend\nbackend\ndatabase", size=16, color=GREY, anchor="ma", max_width=120)

    arrow(d, (972, 350), (1046, 350), color=TEAL, width=4)
    d.text((1009, 325), "HTTPS", font=font(14), fill=GREY, anchor="ma")

    footer(d, w, h, "Source: ADR-002, ADR-003, ADR-005, V1__baseline.sql, SecurityConfig.java. The diagram is a runtime view, not a class diagram.")
    img.save(OUT / "fig2-architecture.png", quality=95)


def figure_traceability() -> None:
    w, h = 1800, 1080
    img = Image.new("RGB", (w, h), WHITE)
    d = ImageDraw.Draw(img)
    title(d, "Traceability chain: FR-12 from requirement to CI evidence",
          "Each hop is an artefact in the repository. The chain is deliberately one requirement, not a picture of the whole RTM.")

    steps = [
        ("REQUIREMENT", "SRS FR-12", "staff registers one parcel"),
        ("DESIGN", "sequence-staff-intake.puml", "POST /parcels; 201 / 409"),
        ("CONTRACT", "openapi.yaml", "POST /parcels; FR-12 + FR-17"),
        ("CODE", "ParcelController -> RegistrationService", "controller -> service"),
        ("TEST", "ParcelRegistrationIntegrationTest", "6 tests, including duplicate + shelving"),
        ("EVIDENCE", "CI run 43009104923", "backend job green; 90 tests, 0 skipped"),
    ]

    x0, y0, bw, bh, gap = 360, 180, 1080, 105, 13
    for i, (kind, name, detail) in enumerate(steps):
        y = y0 + i * (bh + gap)
        fill = PALE_BLUE if i < 3 else PALE_TEAL
        outline = BLUE if i < 3 else TEAL
        box(d, (x0, y, x0 + bw, y + bh), fill, outline=outline, radius=16, width=3)
        d.text((x0 + 24, y + 12), kind, font=font(17, True), fill=outline)
        text(d, (x0 + 24, y + 34), name, size=25, color=INK, bold=True, max_width=620)
        text(d, (x0 + 720, y + 36), detail, size=20, color=GREY, max_width=330)
        if i < len(steps) - 1:
            arrow(d, (x0 + bw // 2, y + bh + 2), (x0 + bw // 2, y + bh + gap - 3), color=GREY, width=4, head=11)

    # Bottom evidence strip
    box(d, (90, 900, 1710, 980), PALE_GREY, outline=LINE, radius=14, width=1)
    d.text((110, 916), "WHAT THE CHAIN PROVES", font=font(16, True), fill=GREY)
    d.text((110, 944), "A requirement can be followed to a design, a contract, a controller/service pair, a test class and a green CI run.",
           font=font(21), fill=INK)

    footer(d, w, h, "Source: docs/01-requirements/traceability-chain-FR-12.md. CI numbers are the evidence recorded for the 2026-11-11 baseline.")
    img.save(OUT / "fig3-traceability.png", quality=95)


if __name__ == "__main__":
    figure_process()
    figure_architecture()
    figure_traceability()
    print("Wrote:", *(p.name for p in sorted(OUT.glob("fig*.png"))))
