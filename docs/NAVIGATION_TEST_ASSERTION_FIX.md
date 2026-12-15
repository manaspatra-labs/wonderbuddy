# Navigation test assertion adjustment

The previous regression test required the Home page to contain the literal statement
`st.session_state.active_page = "Explore & Learn"`. That was too implementation-specific:
the navigation action may be delegated to a callback or helper, and the user's current
Home implementation does not need to contain that exact assignment.

This update keeps the important checks:
- the radio widget uses `navigation_selection`, not the application-owned `active_page`;
- Home exposes an Explore & Learn action;
- the age-filtered catalogue is rendered.

No application runtime code, database schema, or product feature is changed by this test-only patch.
