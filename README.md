# Heat Transfer Games — interface release 0.4

This is a drop-in update of the supplied GitHub Pages archive. The original game path, catalogue anchors, SCORM archive name and simulation/assessment version (0.1) are retained. Existing compatible local progress and JSON exports use the original keys and schemas.

## Try it locally
1. Extract the ZIP into a separate directory.
2. Open index.html in a browser, then choose Play game.
3. Use Appearance to switch between Accessible Laboratory (light), Accessible Engineering (dark), High-Contrast Classroom and Monochrome. The choice is remembered where browser storage is permitted. Opening files directly can restrict browser storage; serving the folder over HTTP is preferable.
4. Download HTML is still a single-file offline game. The SCORM package also contains its complete presentation code.

## Deploy to the existing repository
Back up or branch the existing repository. Copy the extracted files and directories into its existing root, retaining the paths. Commit to the test branch first; after testing, merge into the branch serving GitHub Pages. Do not upload the outer ZIP as a single file. Existing public URLs do not change. Before deployment, confirm that the uploaded baseline matches the current repository.

## Reuse the design
- design/themes.css: design tokens, theme palettes, common controls and presentation overrides.
- design/themes.js: appearance selection and persistence, independent of game state.
- tools/sync_design.py: regenerates the inline copies in index.html, games/*.html and SCORM ZIP index.html. Run with Python 3 after changing the design files. Future HTML games must include the markers and the theme picker convention used by HT-G01. The HTML is the distributable artifact, not an external dependency.
- Individual games retain their own layout, calculations, learning logic and canvas visuals. The interface changes appearance, not the physics or challenge rules.

## Challenge geometry preview (0.4)
The proposed thickness, outer radius and volume now update immediately. During a pending trial, the dashed ring shows the last tested outer radius using the same scale; heat-flow arrows are hidden. Heat loss, temperatures, resistance, plotted data and assessment remain based on the last committed experiment. The first prescribed trial in missions 1 and 3 remains intentionally locked. The same behavior is included in the standalone and SCORM releases. Run `node tools/check_preview.cjs` for the source-level interaction regression.

## Accessibility standard
See ACCESSIBILITY.md for the shared development rules and release checklist. Run python tools/check_accessibility.py after changing palette tokens.

## Verification
The supplied original and the revised core physics and assessment source are compared for exact equality, and numerical regression checks are run on a parameter grid. SCORM manifest and integration JS are unchanged. JavaScript syntax and archive/link integrity are checked. Full browser visual/interaction testing and actual Moodle validation remain necessary before deployment.
