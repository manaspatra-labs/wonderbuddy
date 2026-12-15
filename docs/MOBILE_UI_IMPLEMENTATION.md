# WonderBuddy Mobile UI Update

## Design goals
- Keep the existing Streamlit MVP and application/service architecture.
- Make primary navigation and age-profile selection available in the main page area, not hidden in the mobile sidebar.
- Use a clean, professional visual system suitable for learners aged 4–16.
- Make controls comfortable to tap, reduce horizontal scrolling, and stack content into one column on narrow screens.
- Preserve existing learning flows and desktop usability.

## What changed
1. The app starts with the sidebar collapsed.
2. Age-group selection is presented near the top of the main content.
3. Main navigation is presented as a compact horizontal radio navigation. On narrow screens it becomes a two-column, two-row touch-friendly grid.
4. The shared header stylesheet adds responsive spacing, typography, tabs, buttons, radio controls, metrics, chat messages, and reduced-motion support.
5. The Home screen now has a prominent Explore & Learn action and clear subject cards. Choosing a subject takes the learner into Explore & Learn with that subject and its first topic selected.
6. The active package UI and legacy root `ui/` mirror are kept in sync.

## Responsive behaviour
- At 768px and below: content becomes single-column; navigation becomes a two-column grid; action buttons become full width; tabs can scroll horizontally.
- At 380px and below: page gutters and navigation text are tightened for compact phones.
- Desktop retains Streamlit's wide layout with the same four destinations.

## Scope and limitations
This is a responsive Streamlit UI update, not a native mobile application. Streamlit widgets and browser rendering still determine some interaction details. The changes have been syntax-checked and regression-tested, but a real-device browser pass is still recommended on iOS Safari and Android Chrome at 360px, 390px, and 430px widths.
