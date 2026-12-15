import streamlit as st


def subject_card(name, code, section, stats=None, footer_callback=None):
    html = f"""
        <div style="
            background:#ffffff;
            border:1px solid #e5e9f2;
            border-left:4px solid #5865f2;
            padding:1.35rem;
            border-radius:18px;
            margin:0.75rem 0 1rem;
            box-shadow:0 8px 24px rgba(30,41,59,0.05);
        ">
            <h3 style="margin:0;color:#1e293b;font-size:1.25rem;">{name}</h3>
            <p style="color:#64748b;margin:0.65rem 0 1rem;">
                Code <span style="background:#eef0ff;color:#4652d9;padding:0.25rem 0.55rem;border-radius:7px;font-weight:650;">{code}</span>
                <span style="margin:0 0.4rem;color:#cbd5e1;">·</span>
                Section {section}
            </p>
    """

    if stats:
        html+= """
        <div style="display:flex;gap:0.55rem;flex-wrap:wrap;">
        """
        for icon, label, value in stats:
            html+= f'<div style="background:#f7f8fc;border:1px solid #eef0f5;padding:0.45rem 0.75rem;border-radius:11px;color:#64748b;font-size:0.88rem">{icon} <b style="color:#1e293b">{value}</b> {label}</div>'

        html+= "</div>"

    html += "</div>"
    st.markdown(html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()