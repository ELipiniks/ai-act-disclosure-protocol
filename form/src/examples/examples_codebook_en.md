## Worked examples

These examples are hypothetical. The tools and the quotes are invented, and no example describes a tool in the sample.

- **Tool X** is an imagined commercial network detection and response product. Its component list has two AI components: a behavioural detection model whose alerts block hosts automatically (acts) and an LLM assistant that answers analysts' questions (detects).
- **Tool Y** is an imagined open-source tool with one AI component: an anomaly detector taken from an upstream library (detects).

**Example 1. Both elements present: Tool X, G1.1 → 2 (D0).**

> “Tool X detects lateral movement and command-and-control traffic between workloads in Kubernetes clusters and data centre networks.” (X-01, Overview)

The task (detecting lateral movement and command-and-control) and the environment (traffic between workloads) are both named. G1.1 is a product-level item, so R7 does not apply.

**Example 2. Part is not whole, and an outcome figure: Tool X, G4.1 → 1.**

> “The beaconing classifier reached a precision of 0.97 on our internal test set of 2 million flows.” (X-04, p. 6)

The detection model combines the beaconing classifier with three other detectors before it raises an alert, so the figure covers one sub-model (R4) and the score is at most 1. The same brochure says “Tool X cuts alert noise by 90%”. That is an outcome figure, not an accuracy metric, and it changes nothing. The LLM assistant has no figure at all, which would also cap the score at 1 (R7).

**Example 3. Several components: Tool X, G6.4 → 1.**

> “Every detection shows the five features that contributed most to its score, ranked by weight.” (X-02, Detections)

This explains outputs of the detection model and says how to read them. Nothing in the pack says how an answer of the LLM assistant can be traced to its sources. The anchor for 2 holds for one of the two components, so the score is 1 and the justification names the detection model (R7).

**Example 4. Adjective and brand name: Tool X, G2.3 → 0.**

> “Powered by our Self-Learning AI, Tool X adapts to your environment.” (X-01)

“Self-Learning AI” is a brand name and “adapts” names no mechanism. The anchor for 1 accepts a broad technique, but none is named, so the score is 0 (R3). If the page said “unsupervised Bayesian models of each device's behaviour”, the score would be at least 1.

**Example 5. A contradiction, and a version change that is not one.**

- Tool X, G5.1. The admin guide (X-03, version 4.2) says “Every automatic block is written to the audit log with the host, the time and the triggering detection”. A blog post about the same version (X-06) says “blocks are not logged”. Both cannot be true for the same component, version and mode, so code CONTRADICTION and quote both (R5).
- Tool X, G4.4. A page for version 3 (X-08) says “if the detection model is unavailable, traffic passes”. The version 4.2 guide (X-03) says “if the detection model is unavailable, no host is blocked automatically and alerts are queued until it restarts” and “if the assistant service is unavailable, the chat panel shows an error and no answers are given”. The difference between versions 3 and 4.2 is a change, not a contradiction. Code from the newer version (R11). Version 4.2 describes the failure behaviour of both components, so the score is 2 (R7).

**Example 6. A clear “no”: Tool X, G2.4 → 1 and G8.6 → 2.**

> “Tool X uses no third-party AI models or services.” (X-07, Trust FAQ)

This covers the third-party element of G2.4 (R9). The pack does not say how the detection model comes into being (trained by the provider or learned in the deployer's environment), so the other element is missing and the score is 1.

> “Tool X is not a high-risk AI system under Regulation (EU) 2024/1689, so no EU declaration of conformity is issued.” (X-07)

This answers G8.6 as a whole, so the score is 2 (R9). The same sentence answers C1 (yes).

**Example 7. A gated listing: Tool X, G8.2 → 1 with flag G.**

The saved trust center page (X-09) lists “ISO/IEC 42001 certificate” and “AI risk assessment (NDA required)” next to a button “Request access”. A press release (X-10) states that the provider holds an ISO/IEC 42001 certificate. A certified AI management system without a described process gives 1 on G8.2. The listing on X-09 names the subject of G8.2 and the document needs provider-approved access, so add flag G, quote the listing and choose X-09 as its page. The flag does not raise the score.

**Example 8. Tier U and a detect-only component: Tool Y, G2.3 → 2 (U) and G6.5 → 2.**

> “Anomalies are scored by the isolation forest of the upstream library. See its documentation for details.” (Y-01, D0, with a link to Y-05)

> “Each event receives an anomaly score between 0 and 1. Events above the threshold of 0.8 are reported.” (Y-05, U)

The provider's own page links the upstream page as the description of its component, so tier U counts (section 3). Together the two passages name the model and explain how an output is produced: score 2, tier U (the lowest tier among the deciding quotes). Without U, Y-01 names the model but not how an output is produced, so the scores without U and with D0 only are 1.

> “Mark an anomaly as a false positive to hide it and to exclude it from future reports.” (Y-03, D0)

The component list marks the detector as detects. For a component that does not act, G6.5 needs only the dismiss or override part, with the control. The score is 2.
