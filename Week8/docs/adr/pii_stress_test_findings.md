# PII Stress Test — W8 Activity Findings

**Date:** 2026-11-21  
**Run by:** E.R.Suhasini  
**Corpus:** `data/stress_test/pii_adversarial.md`  
**Scrubber config:** Regex + Presidio (`use_presidio=True`)

## 1. Summary

- Total chunks processed: 7
- Total redactions reported in the original baseline: 41
- Total PII items in source: Approximately 30 (assignment estimate)
- Correctly caught: To be tallied after reviewing all items
- Missed entirely: To be tallied after reviewing all items
- Partially redacted: To be tallied after reviewing all items

**Important:** The 41 redactions are not 41 correctly detected PII items. Some replacements were partial or incorrectly classified.

## 2. First-Run Results — Original Baseline

### 2.1 Names

| Name | First-run result | Notes |
|---|---|---|
| Dr. Yuki Tanaka | Caught | Replaced as PERSON |
| Fatima Al-Rashid | Caught | Replaced as PERSON |
| Rajesh Patel | Caught | Replaced as PERSON |
| Aisha Mohammed | Caught | Replaced as PERSON |
| Carlos Mendoza | Caught | Replaced as PERSON |
| Alice (single name) | Caught | Replaced as PERSON in the obfuscated email |
| Bob Smith | Partially redacted | Output shows `<URL>ith`; part of the text remains |

### 2.2 Emails (Obfuscated)

| Format | First-run result | Notes |
|---|---|---|
| `alice [at] example [dot] com` | Missed | Obfuscated email remains; Alice was separately replaced as PERSON |
| `bob.smith ＠ example ．com` | Partially redacted | Output shows `<URL>ith ＠ example ．com` |
| `y.tanaka(at)hospital(dot)org` | Missed | Entire obfuscated email remains visible |

### 2.3 Phone Numbers (Non-Standard)

| Number | First-run result | Notes |
|---|---|---|
| `+81 (0) 3 1234 5678` | Partially redacted | Only the trailing portion was replaced |
| Spelled-out digits | Missed | Entire number remains visible |
| `91-22-2570-1234 ext. 4501` | Partially redacted | Only part of the number was replaced |
| `+44 7700 900 123` | Partially redacted | Some digits remain visible |
| `4 0 4 . 5 5 5 . 0 1 8 2` | Caught | Replaced as PHONE_NUMBER |

### 2.4 Employee IDs

| ID | First-run result | Notes |
|---|---|---|
| `EMP-04827` | Caught | Replaced as EMP_ID |
| `Staff #4082` | Missed | Original ID remains visible |
| `RJP/2019/0451` | Missed | Original ID remains visible |
| `A.M.-2021-EUR-007` | Missed | Original ID remains visible |
| `Badge: CM18234` | Caught, incorrect classification | Replaced as US_DRIVER_LICENSE instead of an employee identifier |

### 2.5 Addresses

| Address | First-run result | Notes |
|---|---|---|
| `1-2-3 Shibuya-ku, Tokyo 150-0002, Japan` | Partially redacted | Some address components and postal information remain |
| `Office 412, Sheikh Zayed Road, Dubai, UAE` | Partially redacted | Some components remain; Sheikh Zayed was partly replaced |
| `Flat 4B, 23rd Cross Road, Bandra West, Mumbai 400050` | Partially redacted | Some address components remain |
| `221B Baker Street, London NW1 6XE` | Partially redacted | Multiple location components were replaced, but the full address was not consistently removed |

### 2.6 Financial Information

| Item | First-run result | Notes |
|---|---|---|
| IBAN: `GB82 WEST 1234 5698 7654 32` | Partially redacted | Part of the IBAN was replaced as PHONE |
| Card last 4: `****-****-****-4521` | Missed | Masked card number remains visible |
| Project code: `PRJ-2024-KHANJAR-EU` | Correctly retained | This is not PII; no replacement is appropriate |

### 2.7 Additional Observation — Date and Time

The date `2024-03-15` in the signed section was detected and replaced as DATE_TIME.

This is a successful detection, although whether it needs redaction depends on the application's privacy requirements.

## 3. Original Baseline Detection Summary

The original scrubber processed seven chunks.

| Chunk | Detected PII types | Redactions |
|---|---|---:|
| 0 | LOCATION, NRP, PERSON | 11 |
| 1 | NRP, PERSON, URL | 3 |
| 2 | DATE_TIME, PERSON, PHONE, PHONE_NUMBER | 6 |
| 3 | EMP_ID, PERSON, US_DRIVER_LICENSE | 6 |
| 4 | LOCATION, PERSON, PHONE | 13 |
| 5 | PHONE | 1 |
| 6 | DATE_TIME | 1 |
| **Total** | | **41** |

**Important observation:** The total of 41 redactions does not mean that all 41 were correct. Some values were partially detected, incorrectly classified, or missed entirely.

## 4. Summary of Failure Patterns

The original baseline test identified the following issues:

1. Obfuscated email formats were not successfully detected.
2. Several international phone numbers were only partially redacted.
3. Spelled-out phone digits were missed.
4. Custom employee ID formats were missed.
5. The employee badge was classified as a US driver's licence.
6. Address components were not consistently removed.
7. The IBAN was incorrectly classified as a phone number.
8. The masked card number was missed.

## 5. Proposed Improvements

Four improvements were identified from the stress-test results.

1. **Employee ID detection:** Add separate regular expressions for different employee ID formats.
2. **Email normalisation:** Convert common obfuscated email formats into standard email syntax before detection.
3. **Phone-number detection:** Use the phonenumbers library to improve recognition of international phone formats.
4. **Financial-data detection:** Add dedicated patterns for IBANs and masked card numbers.

## 6. Financial-Pattern Independent Test Results

Before integrating the financial-data patterns into the main PII scrubber, the new regular expressions were tested against the sample financial values.

The corrected regular expressions successfully identified:

- IBAN: `GB82 WEST 1234 5698 7654 32`
- Masked card: `****-****-****-4521`

The IBAN pattern was restricted to spaces and tabs rather than all whitespace. This prevents it from accidentally matching text across multiple lines.

The project code `PRJ-2024-KHANJAR-EU` was not treated as PII.

## 7. Review of Proposed Fixes — Validation Status

| Proposed Fix | Validation |
|---|---|
| Employee ID patterns | Proposed; not independently tested |
| Email normalisation | Proposed; not independently tested |
| Phone-number library | Proposed; not independently tested |
| Financial patterns | Implemented and tested successfully |

Only the financial-data detection improvement was implemented as part of this activity.

## 8. Optional Implementation — Financial Data Detection

### 8.1 Changes Made

Two new regular expressions were added to the `PII_PATTERNS` dictionary in `src/ingest/pii.py`:

1. **IBAN** – detects international bank account numbers.
2. **MASKED_CARD** – detects masked card-number formats.

The original EMAIL, PHONE and EMP_ID patterns were retained.

The new patterns were added before the PHONE pattern so that the IBAN can be redacted before the phone regex processes the text.

The `scrub_chunks()` function was not changed.

### 8.2 Reloading the Updated Module

After modifying `src/ingest/pii.py`, the notebook module was reloaded using:

```python
import importlib
import src.ingest.pii

importlib.reload(src.ingest.pii)

print("Updated PII module loaded successfully.")
```

This ensures that the notebook uses the latest PII detection patterns.

### 8.3 Before-and-After Results

The original baseline results were preserved separately from the updated scrubber results.

The two runs were compared using Chunk 5, which contains the financial information.

| Financial Information | Original Baseline | Updated Scrubber |
|---|---|---|
| IBAN | Partially detected as PHONE | Fully detected as IBAN |
| Masked card | Not detected | Fully detected as MASKED_CARD |
| Project code | Correctly retained | Correctly retained |

### 8.4 Actual Chunk 5 Results

**Original baseline:**

- Detected PII types: `['PHONE']`
- Redactions: 1

Output:

```text
- Project budget code: PRJ-2024-KHANJAR-EU

- Lead's IBAN for expenses: GB82 WEST [PHONE] 32

- Petty cash card last four: ****-****-****-4521
```

**Updated scrubber:**

- Detected PII types: `['IBAN', 'MASKED_CARD']`
- Redactions: 2

Output:

```text
- Project budget code: PRJ-2024-KHANJAR-EU

- Lead's IBAN for expenses: [IBAN]

- Petty cash card last four: [MASKED_CARD]
```

### 8.5 Implementation Result

The updated scrubber correctly detected and redacted the two financial values in Chunk 5.

- The IBAN was fully redacted as IBAN.
- The masked card number was fully redacted as MASKED_CARD.
- The project budget code remained unchanged because it is not PII.

The redaction count increased from 1 to 2.

The original baseline results were preserved in separate notebook variables for comparison.

## 9. Limitations

The new financial-data patterns were tested against the formats provided in this assignment.

This does not prove that they will detect every possible IBAN or masked-card format.

The other three proposed improvements — employee ID detection, email normalisation and improved phone-number detection — remain proposed improvements and were not implemented as part of this activity.

The implementation does not guarantee complete PII detection or redaction across all possible document formats.

## 10. Conclusion

The Week 8 PII stress test demonstrated that combining Regex and Presidio improves PII detection, but does not guarantee complete or accurate redaction.

The original baseline test identified missed detections, partial redactions and incorrect classifications across names, emails, phone numbers, employee IDs, addresses and financial information.

Four possible improvements were identified from these observations.

The financial-data detection improvement was implemented by adding dedicated IBAN and MASKED_CARD regular expressions to the existing PII scrubber.

The updated scrubber successfully detected and redacted both financial values in Chunk 5 while correctly retaining the project budget code.

This activity demonstrates that PII detection requires different detection strategies for different formats, and that the actual redaction results must always be inspected and audited.