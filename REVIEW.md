# Review of the AI-Generated Code

I reviewed the generated script against `SPEC.md` and checked its behavior using test CSV files.

## 1. A missing mark could accidentally be treated as zero
- **What I checked:** A record with one blank mark.
- **Why it matters:** Treating a blank mark as zero would lower the student's average and could give an unfair grade.
- **How I checked it:** I tested a row with an empty `Mark2` field. The script skips the row and prints a warning instead of calculating an average.

## 2. A mark above 100 could produce an incorrect grade
- **What I checked:** A record containing a mark of 105.
- **Why it matters:** Marks are defined as values from 0 to 100. Accepting 105 could produce an invalid average and grade.
- **How I checked it:** I tested a row containing 105. The script skips the row and reports that marks must be from 0 to 100.

## 3. The grade boundaries are a design assumption
- **What I checked:** The grade rules in the specification and the `get_letter_grade` function.
- **Why it matters:** The assignment gives 90 and above as an example for A, but does not define every other grade boundary. Different institutions may use different grading scales.
- **How I checked it:** I compared the function with the explicit bands written in `SPEC.md`. They match: A >= 90, B >= 80, C >= 70, D >= 60, otherwise F. The remaining bands are stated project assumptions and should be changed only if the mentor specifies a different scale.

## Overall result
The script follows the written specification for the supplied synthetic data and the listed edge cases. The grade bands below A are documented assumptions, not universal grading rules.
