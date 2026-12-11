from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Inches, Pt


def add_slide(prs, title_text, bullets, subtitle_text=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(250, 250, 250)

    # Top black accent bar
    bar = slide.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.14))
    bar.fill.solid()
    bar.fill.fore_color.rgb = RGBColor(9, 9, 11)
    bar.line.fill.background()

    title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.6), Inches(8.4), Inches(1.0))
    tf = title_box.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = title_text
    p.font.size = Pt(32)
    p.font.bold = True
    p.font.color.rgb = RGBColor(9, 9, 11)

    if subtitle_text:
        sp = tf.add_paragraph()
        sp.text = subtitle_text
        sp.font.size = Pt(16)
        sp.font.color.rgb = RGBColor(82, 82, 91)

    body_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.9), Inches(8.4), Inches(4.8))
    btf = body_box.text_frame
    btf.word_wrap = True
    for i, item in enumerate(bullets):
        bp = btf.paragraphs[0] if i == 0 else btf.add_paragraph()
        bp.text = f"•  {item}"
        bp.font.size = Pt(19)
        bp.font.color.rgb = RGBColor(24, 24, 27)
        bp.space_after = Pt(14)


def main():
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)

    add_slide(
        prs,
        'AlumniConnect',
        [
            'College Alumni Networking & Placement Referral Portal',
            'Connecting new-batch students directly with verified college seniors',
            'Built with Python, Django 6.1, SQLite & Minimal Monochrome UI',
        ],
        subtitle_text='Class Project Presentation',
    )
    add_slide(
        prs,
        'The Problem',
        [
            'Final-year students struggle to find trustworthy referrals for placements.',
            'Cold messages on public platforms like LinkedIn often go unanswered.',
            'No central college directory exists to filter seniors by company, role, or city.',
            'Alumni want to help juniors, but lack a dedicated channel to post openings.',
        ],
    )
    add_slide(
        prs,
        'The Solution & Core Features',
        [
            'Role-Based Profiles: Students & Alumni with batch, company, designation, location & skills.',
            'Multi-Criteria Directory: Instant search by Designation, Company Name, and Location.',
            'LinkedIn-Style Connections: Send requests with a note; accept, decline, or withdraw.',
            'Vacancy & Referral Board: Alumni post jobs/internships; students request referrals in 1 click.',
            'Direct Messaging: Split-pane inbox with vacancy context and live polling.',
        ],
    )
    add_slide(
        prs,
        'Database & System Architecture',
        [
            'Architecture: Django MVT (Model–View–Template) with SQLite.',
            'Profile: OneToOne with User (role, batch_year, company, designation, location).',
            'ConnectionRequest: sender, receiver, note, status (pending/accepted/rejected).',
            'Vacancy: posted_by, title, company, location, job_type, compensation.',
            'Message: sender, receiver, optional vacancy context, body, is_read.',
        ],
    )
    add_slide(
        prs,
        'Live Demo Sequence',
        [
            '1. Open Landing Page (/) — review live alumni & vacancy metrics.',
            '2. 1-Click Demo Login as Junior Student (arjun_2026).',
            '3. Search Directory by Company ("Google") & Location ("Bengaluru").',
            '4. Send Connection Request & browse Vacancy Referral Board.',
            '5. Switch to Senior Alumni (rohan_google) — Accept request & reply in Messages.',
        ],
    )

    out_path = '/home/ubuntu/alumni-portal/Alumni_Portal_Presentation.pptx'
    prs.save(out_path)
    print(f'Saved {out_path} ({len(prs.slides)} slides)')


if __name__ == '__main__':
    main()
