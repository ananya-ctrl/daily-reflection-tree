def build_summary(state):
    locus = state.dominant_locus()
    orientation = state.dominant_orientation()
    radius = state.dominant_radius()

    pattern_name = get_pattern_name(locus, orientation, radius)
    pattern_meaning = get_pattern_meaning(locus, orientation, radius)
    strength = get_strength(locus, orientation, radius)
    next_step = get_growth_tip(locus, orientation, radius)

    answered_count = len(state.answers)
    visited_count = len(state.visited_nodes)

    summary = (
        "FINAL REFLECTION SUMMARY\n\n"
        f"Pattern observed: {pattern_name}\n\n"
        f"What this suggests: {pattern_meaning}\n\n"
        f"Current strength: {strength}\n\n"
        f"Suggested next step: {next_step}\n\n"
        f"Session stats: {answered_count} questions answered, "
        f"{visited_count} total nodes visited."
    )

    return summary


def get_pattern_name(locus, orientation, radius):
    if locus == "victim" and orientation == "entitlement" and radius == "self":
        return "Reactive self-protection pattern"

    if locus == "victor" and orientation == "contribution" and radius == "other":
        return "Constructive responsibility pattern"

    if locus == "victim" and orientation == "entitlement":
        return "Externalized expectation pattern"

    if locus == "victor" and orientation == "contribution":
        return "Growth-oriented agency pattern"

    if radius == "other":
        return "Relational awareness pattern"

    if radius == "self":
        return "Self-focused coping pattern"

    return "Mixed reflection pattern"


def get_pattern_meaning(locus, orientation, radius):
    locus_text = {
        "victim": "You are currently reading the situation more through outer pressure than inner agency.",
        "victor": "You are currently reading the situation with a meaningful sense of ownership and agency.",
        "tie": "You are noticing both external conditions and your own role in a balanced way."
    }

    orientation_text = {
        "entitlement": "Your reflection leans more toward expectation than contribution at the moment.",
        "contribution": "Your reflection leans toward contribution, responsibility, and improvement.",
        "tie": "Your reflection contains both expectation and contribution."
    }

    radius_text = {
        "self": "Your attention is mostly centered on your own experience and protection.",
        "other": "Your attention includes the wider impact on other people too.",
        "tie": "Your attention is holding both self and others with relative balance."
    }

    return (
        f"{locus_text[locus]} "
        f"{orientation_text[orientation]} "
        f"{radius_text[radius]}"
    )


def get_strength(locus, orientation, radius):
    good_signs = 0

    if locus == "victor":
        good_signs += 1
    if orientation == "contribution":
        good_signs += 1
    if radius == "other":
        good_signs += 1

    if good_signs == 3:
        return "High reflective maturity in this session."
    if good_signs == 2:
        return "Good reflective direction, with some room for deeper growth."
    if good_signs == 1:
        return "Some healthy movement is present, but the pattern is still mixed."
    return "This reflection suggests a defensive or stuck pattern right now."


def get_growth_tip(locus, orientation, radius):
    if locus == "victim" and orientation == "entitlement" and radius == "self":
        return (
            "Ask yourself: 'What is one action that is fully in my control today?' "
            "Then do that one thing before expecting change from others."
        )

    if locus == "victor" and orientation == "contribution" and radius == "other":
        return (
            "Keep your responsible and wide-angle mindset, but make sure care for others "
            "does not make you ignore your own honest needs."
        )

    if locus == "victim":
        return (
            "Reclaim one small area of control. Even a small chosen action can reduce helplessness."
        )

    if orientation == "entitlement":
        return (
            "Shift the inner question from 'What should I be getting?' to "
            "'What can I contribute or clarify here?'"
        )

    if radius == "self":
        return (
            "Before your next action, pause and include one other person's perspective."
        )

    return (
        "Keep building the combination of agency, contribution, and wider care. "
        "That is the healthiest long-term direction."
    )