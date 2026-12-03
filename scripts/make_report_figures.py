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

INK = "#111111"
TEAL = "#0F766E"
BLUE = "#2563EB"
AMBER = "#B45309"
RED = "#B91C1C"
GREY = "#4B5563"
LINE = "#9CA3AF"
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


def title(draw: ImageDraw.ImageDraw, value: str, subtitle: str | None = None,
          size: int = 42, sub_size: int = 21) -> None:
    draw.text((80, 42), value, font=font(size, True), fill=INK)
    if subtitle:
        draw.text((80, 100), subtitle, font=font(sub_size), fill=GREY)


def footer(draw: ImageDraw.ImageDraw, width: int, height: int, value: str) -> None:
    draw.line([(80, height - 58), (width - 80, height - 58)], fill=LINE, width=1)
    draw.text((80, height - 44), value, font=font(15), fill=GREY)


def centered_title(draw: ImageDraw.ImageDraw, width: int, value: str,
                   subtitle: str, size: int = 44, sub_size: int = 24) -> None:
    draw.text((width // 2, 40), value, font=font(size, True), fill=INK, anchor="ma")
    draw.text((width // 2, 102), subtitle, font=font(sub_size), fill=INK, anchor="ma")
    draw.line([(80, 152), (width - 80, 152)], fill=GREY, width=2)


def table(draw: ImageDraw.ImageDraw, x: int, y: int, widths: list[int],
          rows: list[list[str]], row_heights: list[int], body_size: int = 27) -> int:
    total = sum(widths)
    # outer frame and header rule
    draw.rectangle((x, y, x + total, y + sum(row_heights)), outline=INK, width=2)
    draw.line([(x, y + row_heights[0]), (x + total, y + row_heights[0])], fill=INK, width=2)
    # vertical rules
    cx = x
    for width in widths[:-1]:
        cx += width
        draw.line([(cx, y), (cx, y + sum(row_heights))], fill=GREY, width=1)
    # horizontal rules
    cy = y
    for height in row_heights[:-1]:
        cy += height
        draw.line([(x, cy), (x + total, cy)], fill=GREY, width=1)
    # text
    cy = y
    for row_index, row in enumerate(rows):
        cx = x
        for col_index, value in enumerate(row):
            text(
                draw,
                (cx + 12, cy + 10),
                value,
                size=body_size if row_index else body_size,
                color=INK,
                bold=(row_index == 0),
                max_width=widths[col_index] - 24,
            )
            cx += widths[col_index]
        cy += row_heights[row_index]
    return y + sum(row_heights)


def figure_process() -> None:
    w, h = 1800, 920
    img = Image.new("RGB", (w, h), WHITE)
    d = ImageDraw.Draw(img)
    centered_title(
        d, w,
        "Hybrid process: plan-driven spine, incremental delivery",
        "Plan-driven spine: WBS, owners, change log, RTM. Incremental loop: demo → review → retrospective → next increment.",
    )

    rows = [
        ["Sprint", "Weeks", "Goal", "Output"],
        ["Sprint 0", "Week 1", "Topic, repository, user research", "v0.0.1; four questionnaires; team charter"],
        ["Sprint 1", "Week 2", "Requirements and design baseline", "SRS; five ADRs; twelve UML sources; ERD"],
        ["Sprint 2", "Weeks 3–4", "Core vertical slice", "intake → handover; v0.2.0; integration tests"],
        ["Sprint 3", "Weeks 5–6", "Progress review and P0 recovery", "review pack; CR-034–036; QA evidence"],
        ["Sprint 4", "Weeks 7–8", "Test pass, report, presentation", "39 CRs; six defects closed; final report"],
    ]
    widths = [230, 190, 490, 850]
    heights = [55, 120, 120, 120, 120, 120]
    table(d, 20, 180, widths, rows, heights, body_size=34)

    d.text((w // 2, 880),
           "One task ID and owner per task; Wednesday checkpoint; Sunday logbook; non-author review; protected branches.",
           font=font(23), fill=INK, anchor="ma")
    img.save(OUT / "fig1-process.png", quality=95)


def figure_architecture() -> None:
    w, h = 1800, 920
    img = Image.new("RGB", (w, h), WHITE)
    d = ImageDraw.Draw(img)
    centered_title(
        d, w,
        "Runtime architecture: one transaction around the handover",
        "Browser -> Nginx -> Spring Boot -> PostgreSQL. Actors: Resident, Staff, Owner, Admin.",
    )

    rows = [
        ["Tier", "Components", "Responsibility"],
        ["Client", "Vue 3 SPA; Vue Router; Pinia; Axios", "role guard; single API client"],
        ["Edge", "Nginx: static SPA; /api proxy; port 80", "one origin; no CORS"],
        ["Service", "Spring Boot: Security/JWT; Controllers; Services; Repositories; Audit aspect",
         "state changes; one transaction; audit"],
        ["Data", "PostgreSQL 16: 9 tables, 18 FKs; Flyway V1–V4",
         "row locks; unique constraints; optimistic version"],
    ]
    widths = [240, 820, 680]
    heights = [55, 120, 120, 145, 120]
    table(d, 30, 185, widths, rows, heights, body_size=34)

    d.text((w // 2, 795),
           "Handover transaction: pickup code → parcel → location → handover → audit",
           font=font(28, True), fill=INK, anchor="ma")
    d.text((w // 2, 835),
           "Audit: actor from session; before/after snapshots; phone masking. Deployment: Docker Compose; Nginx :80; Spring Boot :8080.",
           font=font(23), fill=INK, anchor="ma")
    d.text((w // 2, 875),
           "The database is the final guard: one active parcel per location, one handover per pickup code.",
           font=font(23), fill=INK, anchor="ma")
    img.save(OUT / "fig2-architecture.png", quality=95)


def figure_traceability() -> None:
    w, h = 1800, 900
    img = Image.new("RGB", (w, h), WHITE)
    d = ImageDraw.Draw(img)
    centered_title(
        d, w,
        "Traceability chain: FR-12 from requirement to CI evidence",
        "Each hop is a repository artefact; the chain is one requirement, not the whole RTM.",
    )

    rows = [
        ["Hop", "Artefact", "What it proves"],
        ["Requirement", "SRS FR-12", "staff registers one parcel"],
        ["Design", "sequence-staff-intake.puml", "POST /parcels; 201 / 409"],
        ["Contract", "openapi.yaml", "POST /parcels; FR-12 + FR-17"],
        ["Code", "ParcelController → RegistrationService", "controller → service"],
        ["Test", "ParcelRegistrationIntegrationTest", "6 tests: duplicate + shelving"],
        ["Evidence", "CI run 43009104923", "backend job green; 90 tests, 0 skipped"],
    ]
    widths = [240, 760, 760]
    heights = [55, 95, 95, 95, 95, 95, 95]
    table(d, 20, 180, widths, rows, heights, body_size=34)

    d.text((w // 2, 850),
           "A requirement can be followed to a design, a contract, a controller/service pair, a test class and a green CI run.",
           font=font(23), fill=INK, anchor="ma")
    img.save(OUT / "fig3-traceability.png", quality=95)


if __name__ == "__main__":
    figure_process()
    figure_architecture()
    figure_traceability()
    print("Wrote:", *(p.name for p in sorted(OUT.glob("fig*.png"))))
