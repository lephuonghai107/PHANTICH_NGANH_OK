# Investment Research Report Revision

## Take in sector evidence and voice before writing

- For a sector assignment, run the intake first and read its output before
  building the Sector Profile or writing any slide:
  `python scripts/nganh_intake.py --sector <sector-id-or-name>` from the
  repository root (see `AGENTS.md` and `intelligence/README.md`). The intake
  clones or pulls
  [vn-equity-report-intelligence](https://github.com/lephuonghai107/vn-equity-report-intelligence),
  crawls published sector reports for that sector, extracts their data,
  learns the analytical voice, and writes
  `.cache/intake/<sector>/SECTOR_BRIEF.md`, a sector `VOICE_PROFILE.md`, and
  `intake_manifest.json` recording which intelligence commit and sources the
  brief came from.

- Treat the brief as internal working material, not as the house view. Its
  driver and risk signals, extracted forecast lines and recorded broker
  ratings are reference points to reconcile against primary sources (financial
  statements, disclosures, sector statistics, the house model) and to explain
  where the house forecast differs. Never copy source wording, never adopt a
  source recommendation or target price as the house conclusion, and never
  name a source brokerage in the published report.

- Apply the learned voice as abstract rules (sentence length, number density,
  causal connectors, structure order, sentence frames) together with the
  house wording standard in `standards/01-quy-chuan-hanh-van.md`; the house
  standard wins any conflict. Fill every data gap the brief lists from a
  primary source, or state plainly that it is unverified. If the intake
  returns no sector report, widen the sources or use the intelligence
  discovery bundle as `intelligence/README.md` describes instead of writing
  the sector thesis from memory, and rerun the intake each quarter or when
  sector results and events move.

## Start from the source and the standing rules

- Read the latest checked version, the source documents the user supplied for the sector or company, and the standing report preferences in memory before rewriting any slide. Treat the memory rules as current and let them override the defaults in this skill.

- Identify the exact base version to inherit or revert to, the parts the user has locked, and the next version number before editing. Keep the old version untouched so the user can roll back.

- Distinguish a concrete correction from a structural or thesis change. Execute a concrete correction directly. When the user asks to review wording first, or the change would merge sections, move the thesis, restyle the whole deck, add a new header, shorten bullets throughout, restructure the summary, or test an uncertain design direction, present options or build only the requested demo on one representative slide, or on the small set of slides the user named, and leave the official version untouched until the user approves it.

- Apply an approved demo exactly as approved, and treat a partial approval as approval of the parts the user accepted plus a correction list for the rest. Do not restart the design or quietly widen the scope. When the user narrows the work to one slide, change that slide only.

- Treat a rejected demo as a direction signal, even when the user gives no detail. Do not defend the demo or press for reasons. Change the presentation direction visibly in the next demo rather than polishing the rejected one, and keep the official version untouched. A demo the user has not approved never becomes the layout standard, and the user moving to another task is not approval. Later versions inherit the last approved base, not the unapproved demo.

- Reconstruct the economics from the source before writing. Do not infer the mechanism from a slide title, a chart label, or general sector knowledge when the supplied documents cover it.

## Audit before editing

- Map each key metric and idea to one home slide before revising a section. Let other slides refer to the mechanism in words instead of repeating the same number, chart, or claim.

- Check duplication across sections, not only within the named slide. Search the full deck for repeated metrics, repeated chart data, stale source lines, removed companies or terms, and every instance of the pattern the user just corrected.

- Verify each term against the source documents before using it. Replace unexplained abbreviations and mistranslated labels with plain language, and explain a necessary technical term where it first appears.

- Separate reported data, company plans, forecasts, and test assumptions in both text and visuals. Never invent a figure, a source, or a causal link to fill a slide.

- Check that sector evidence really describes the sector. Label company data as a named representative example rather than letting it read as a sector average, state the input assumptions under any sensitivity figure, and reconcile supply and demand equations across production, imports, exports, consumption, and every capacity source the report mentions elsewhere. When the user explicitly removes a representative or scenario label from a slide, keep that traceability in the workbook or audit note instead of putting the label back.

- When the user asks what major errors remain, answer with a ranked list of material weaknesses before proposing a new version. Rank by effect on cash flow, valuation, or the investment conclusion, and sort every item into one of three groups, what you can fix now, what needs a decision from the user or the investment committee, and what only outside evidence can close. Within each group keep technical errors, thesis contradictions, and release gates apart, explain each next step in plain words, and then fix only the items the user selects. A request to keep improving is not by itself evidence that a new version is warranted.

- Treat official release as gated by evidence, not forecasting. Reconcile capital spending with depreciation, the enterprise value to equity value bridge, discount rate inputs, and terminal value share, and keep the report unreleased with no recommendation or target price while a material gate stays open. An open gate blocks the recommendation, the target price, and the release label. It does not block building the forecast or the valuation on labelled assumptions, and it is never a reason to stop work the user has already directed.

## Learn from an exemplar without importing its conclusions

- When the user supplies a model, sample reports, or a reference repository to learn from, audit the exemplar before editing. Deduplicate the supplied files by content first, then separate three layers in working notes. The first layer is method, meaning driver structure, statement links, argument order, thesis placement, sentence pattern, and layout system. The second layer is assumptions and figures. The third layer is claims and branding, which never transfer.

- Apply the method layer as directed. Treat the assumption layer as a proposal until the user approves it, however strong the exemplar looks. Present every material conflict with the settled assumptions, with the value per share effect of adopting the exemplar input, and wait for approval before it changes the headline. Learning from a file and adopting its assumptions are two separate decisions.

- When the user approves adopting exemplar assumptions, apply exactly the approved set, keep every settled decision the approval did not mention, and bridge the headline change from the previous version assumption by assumption in value per share. State which exemplar inputs were not adopted and why.

- Extract style as reusable rules, not surface imitation. Record how the exemplar opens, where the conclusion sits, how each bullet carries one driver or risk, how terms are explained, and how sections sequence from thesis to valuation. Apply those rules to the current company evidence and check the result against the standing report preferences, which win any conflict.

## Forecast on labelled assumptions and check against consensus

- Classify every period before modelling. A year that has not ended is a forecast year in the model, the charts, and the text, and its cash flow enters the valuation with the timing factor the reference models use. Never make a forecast wait for an audited full year statement that cannot exist yet, and never let a later version quietly reclassify a forecast year as history. Search the model, the headers, and the text for the period labels on every version.

- Search the documents the user already supplied, the workbook, and memory before asking the user for data. When something is genuinely missing, name the exact fields, the period, and the decision they affect. When the user has supplied the data or chosen the assumption source, apply it, label it as an assumption with its source, and do not ask for it again or rebuild it into a new evidence gate.

- Carry a decision and assumption log from version to version. Record each assumption the user settled, its source, and the version where it was settled, then check the new version still applies every settled decision before delivery. A settled decision stands until the user changes it, and a fixed error that reappears in a later version is a delivery failure, not a new finding.

- When the user directs a consensus basis, take the median of the named brokers' earnings and forward forecasts to serve the forecast, and do not take the median target price unless the user asks for it. Show which brokers entered each median, how many, and which fields had too few observations to use. Keep the discount rate and other policy inputs the user settled in the model, and treat a sample report input as a sensitivity unless the user adopts it.

- Check the model against the brokers before calling it reasonable. Bridge any valuation gap to the broker range assumption by assumption, in value per share, covering margin, volume, price, discount rate, terminal assumptions, and bridge items such as cash, debt, provisions, and minority interest. Explain the gap from those quantified differences, never from a general claim about conservatism. When brokers conflict on a material assumption, present the conflict and your recommendation and wait for the user to approve before updating the model.

- Flag any assumption applied beyond the horizon its source supports. When the user adopts a broker margin, growth rate, or price path for the whole forecast including the terminal year, apply it as directed, and state the value per share that comes only from extending it past the source horizon so the committee can see the extrapolation.

- Keep project entitlement terms apart. State the ownership stake, the consolidation share, the revenue model such as gross sales or a transport fee only, the capital share, and the profit share as separate facts, each from the supplied documents. Answer what the entitlement actually is from those documents first, and name only the term the documents do not state.

- Apply any project probability symmetrically. When capital spending is probability weighted, weight the same project revenue, margin, depreciation, working capital, borrowing, minority interest, and dividends by the same probability, project by project. Weighting the cost without the income, or the income without the cost, is a model error to report and fix, and the correction needs its own per share bridge.

- Check the final explicit forecast year before it enters the terminal value. Compare its capital spending with depreciation and with revenue, and state whether a low final year figure is being carried into perpetuity. Show a normalised maintenance capital spending sensitivity in value per share, alone and combined with other bridge adjustments, and treat the normalisation standard as a user or committee policy decision. Do not change the headline on an unapproved standard, and do not bury the sensitivity either.

- Grade project contract evidence before it moves the thesis. A ceremony, site handover, memorandum, or framework agreement changes wording only. Contractor selection and financing terms narrow execution risk. Only a signed agreement stating volume, price or fee, and minimum purchase terms supports raising offtake assumptions or the headline. State the highest tier actually evidenced and the exact term still missing.

- Audit the investment thesis separately from technical correctness. Check each thesis claim against the model assumptions behind it and against the sample report the user supplied, beyond revenue alone, for direction, magnitude, and timing. Report a true contradiction apart from a deliberate difference in assumptions, and when the user asks to skip technical issues, answer the thesis question only.

## Write bullets that prove the slide claim

- Keep at most four bullets on a slide unless the standing rules say otherwise. Give each bullet one main idea that directly supports the claim above it.

- Write each bullet as one opening claim plus at most one explanatory sentence. State what is happening, why it happens, and what it means for margin, market share, cash flow, or risk, without making the prose terse or mechanical. Bold only the opening claim when the standing format requires emphasis, and keep the explanation and figures in regular weight with no highlight fills.

- Avoid repeating numbers that the chart or table below already shows. Keep a number in the text only when it adds new evidence or makes the mechanism materially clearer.

- Use plain professional Vietnamese for a general investor. Cut journalistic filler, abstract slogans, and empty transitions, and prefer a concrete subject and a short sentence.

- Read every sentence that contains a semicolon after editing. Merge or rewrite any clause after the semicolon that repeats the claim, verb, or consequence before it instead of adding a new point.

- Never run a terminology or wording replacement blind across the deck. List every hit first, then read each changed sentence in place and fix repeated conjunctions, repeated verbs, broken grammar, and any variant the replacement missed. A bulk replacement is not finished until its side effects have been proofread.

- Build an executive summary from the whole report, not from its headings. Give the overall picture first, then one conclusion for each major segment, prioritise forecast and decision figures over repeated history, and do not repeat the same figure across summary slides.

## Build charts a reader can decode at a glance

- Give each chart one investment question to answer, and title it with a short sentence that states what the chart means. Split the chart when it mixes units, denominators, periods, or populations that a reader could confuse, and never use a generic evidence label as the title.

- Keep bar charts on a zero baseline, label values directly, and align each label, bar, and value on one row or column. Do not leave a wide empty gap between a label and its value.

- Distinguish completed periods, the current partial period, and forecasts with the exact fill and transparency rules in memory. Apply the same treatment to every chart of the same type.

- Prefer two balanced supporting charts under the analysis text when the standing format requires them. Keep specialised layouts such as Porter, SWOT, and value chain diagrams in their own structure instead of forcing the standard grid.

- Remove chart gridlines, borders, and background fills when the standing format requires a clean white page. Check that removing them did not also remove the axis meaning, units, or period labels.

- Test every chart by reading it cold. If a reader cannot say what rose, what fell, over what period, and why it matters within a few seconds, redesign the chart instead of adding more text.

- Make the text and the chart read as one argument. Place each conclusion beside the evidence that proves it, drop numbering or reading instructions that only explain the layout, and do not leave a chart whose numbers no bullet interprets or a bullet whose evidence is nowhere on the slide.

## Build diagrams and standalone graphics that stay legible

- Keep the approved structure of a value chain or process diagram and simplify the annotation layer first. Put the quantitative figure inside or directly beside the step it describes, use one short plain label per step, and move denominator, period, and traceability detail to the workbook when the slide label must stay short.

- Check diagram geometry before judging style. Confirm every word sits fully inside its frame, labels in one row or column share a baseline, images and icons in one set share size and centre alignment, and no image reads as clearly larger than its neighbours. Remove shadows, dashed outlines, background motifs, and decorative rules unless the approved design calls for them.

- Draw each flow connector as one thin line with an arrowhead only where the flow ends, unless the approved design shows otherwise. After any edit to a connector, zoom in and confirm the arrowhead is present, no stray arrowhead or rule segment survives, and the return or recycling path is drawn as its own route rather than implied.

- For a standalone short video graphic, design at the exact aspect ratio the user named and deliver a still image unless a video file was requested. Use a plain background matching the report format, cut words until one hero factor or growth figure carries the frame, centre large and small text on the same axis, and keep supporting detail off the graphic when it competes with the hero figure.

- When a process step belongs on the connector, write the step name on or along the arrow instead of adding another shape block. Place a label that follows a trend line beside the line with clear clearance, and verify at full size that the label never touches or crosses the line.

- Explain an unfamiliar ratio from the supplied sector documents before redrawing its chart. State the numerator, the denominator, and what the ratio is not, then label the chart so a viewer cannot mistake it for a different share or total.

## Apply one correction to every similar slide

- Treat a correction on one slide as a rule for the deck when the user says other slides are the same, and search for similar cases even when they do not. Report the scope you checked.

- When refining an approved base, change one design variable at a time for subjective improvements such as font size, spacing, or background, so the user can judge that change against the approved base version. This does not apply to a rejected demo, where the direction itself must change visibly.

- Keep the type hierarchy readable from the section title down to the slide claim and bullets. Do not let a lower level claim become larger or heavier than the levels above it.

- When the user asks to revert, restore the exact named version and then apply only the new instruction. Do not approximate the old design from memory.

## Verify visually and deliver the new version

- Copy [the pre-delivery checklist](references/pre-delivery-checklist.md) into the working folder at the start of a revision and fill every row with the slides or pages checked. Work from the exported files being sent rather than the editable source or a successful build log, do not deliver while an applicable row is blank or failed, and recheck the affected rows on the new export after each fix.

- Deliver the files with a short note on what changed from the previous version, what scope was audited, and which facts remain unconfirmed. Do not claim an institutional standard that the visual check has not established.

## Available connectors

- [Google Drive](/opt/hatch/connectors/google_drive/CONNECTOR.md) for finding source documents and report files the user keeps there.

- [Google Docs](/opt/hatch/connectors/google_docs/CONNECTOR.md) for reading source notes kept as documents.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Share the deduplication map itself when repetition spans several sections, so the user can approve which slide owns each metric before any slides are merged.

## Reference files

- [Pre-delivery checklist](references/pre-delivery-checklist.md) holds the fill-in delivery checks for layout, evidence, cross-file figures, period classification, the carried decision log, consensus composition, exemplar approval, demo approval, probability symmetry, terminal year capital spending, contract evidence tier, and valuation release gates. Open it with `muse.read` at the start of every revision and copy it into the working folder.
