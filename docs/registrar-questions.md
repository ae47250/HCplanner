# Questions for the Registrar (rolling list)

Status (Dec 6, 2026): 52 questions, 1 answered (23). This one file holds both lists: sections A-E are for the Registrar; section G is for departments (it also holds
questions 47-51, added later at the bottom; 49 and 51 are Registrar questions, the others department questions). Question 52 is for Engineering and Modern Languages.
Status: **on hold. Not sent; we are not asking the Registrar until further notice (owner, Nov 30, 2026).**
Add new questions at the bottom of the right section. Every open question that affects a student is also printed in that student's plan (the list itself is on hold). When one is answered, move it to `data/2026-27/rulings.md`
with the answer, who gave it and the date, and change the data or rule it affects.

Each entry: the question, where it comes from, and what HCplanner does until it is answered.

## A. Counting rules

1. **Can a major's courses also count toward the Core?** Plans now assume yes (owner decision below); the stricter reading (no) stays available. With overlap allowed,
   several heavy majors fit in 35 units; without it, some need more than 35. Source: catalogue p.12 is silent; noted in
   `major-additions.json`. **Owner decision, Dec 6, 2026 (Agust): plans count a major's courses toward Core Knowledge areas** (the
   Registrar has not confirmed it). Measured Dec 6, 2026 (first-year Fall 2026 students, basic math; Engineering with calculus):
   Business Finance 10.25 -> 13.25 free courses; Economics + Business 3.75 -> 6.75; Engineering BS -2.25 -> 0.75, and its approval terms 6 -> 2
   and extra-tuition periods 4 -> 0. A course can fill only one Knowledge area, and two courses of one department cannot both fill HS, LA or
   SM/SL (different disciplines), so ECO 113 and ECO 114 cannot both be the two HS courses. HCplanner: each plan names the courses it counts
   twice and says what the free number would be if the answer is no (plan note "Ask the Registrar: may one course count for both ...").
   Status of the change: built in PR #2 (to-do item I); the live plugin assumes no until it is merged, and yes after. If the Registrar says no,
   switch the default back (the cautious reading stays available).
2. **Can a minor's courses also count toward the Core?** Same question for minors. **Owner decision, Dec 7, 2026 (Agust): yes, majors and
   minors.** HCplanner: plans count minor courses toward Core Knowledge areas (catalogue p.12 limits sharing only between programs, and the
   Core is not called a program). One setting controls majors and minors; the one certificate (Social Justice Leadership) is on the same
   setting, which the owner has not decided separately (see question 28). Independent reader also flagged it.
3. **42 courses whose Core area differs between the Core list and the course's own description.** List:
   `data/2026-27/core-conflicts-for-registrar.md`. HCplanner: counts the course either way and flags it.

## B. Units not stated in the catalogue

4. **Units of EDU 499, MUS 499, THR 499** (Major Comprehensive Evaluations). HCplanner: 1 unit each, flagged
   in the plan. (CLA 499 = 0.5, GEO 496 = 0.25 and ENV 496 = 0.25 were worked out from program totals:
   `unit-overrides.json`; ENV 496 added Nov 30, 2026 from the Environmental Geology total of 7.25 Geology courses.)

## C. Courses a program names that are not in the 2026-27 course listings

5. HCplanner leaves these out of the choices and plans with the listed options:
   - Computer Science BA: CS 335
   - Theological Studies (ethics): THS 322 (THS 321 exists; misprint?)
   - Sustainability Studies: GEO 336 / GEO 334 (both printed, neither listed)
   - Environmental Science, Geochemistry track: CHE 351
   - Elementary Education cognate: HIS 227
   - Gender Studies list: HIS 255, SOC 225, SPA 329, SPA 429
   - Race and Ethnic Studies: SPA 439; World Religions: SOC 335, THS 354
   - Archaeology / Art: ARTH 339; Biology exclusions BIO 301, 302; Biochemistry exclusion CHE 372
   - Medieval-Renaissance: HIS 244, 326, 327; German: GER 457; Philosophy: PHI 457, 471 (check whether listings continue)

## D. Misprints and totals that do not add up

6. Elementary Education: p.93 says "MAT 213 Elementary Math Concepts"; the listing is EDU 213. HCplanner plans EDU 213.
7. Elementary Education total: "15 units in major plus 1 cognate = 16.5" does not add up as printed.
8. Chemistry BS cognate printed "MMAT 121". HCplanner reads MAT 121.
9. Health and Movement Studies minor: "KIP 161; KIP 161 or KIP 327" (KIP 161 twice); items add to 7 against a stated 6.
   HCplanner reads it as "KIP 161 or KIP 327" (6 courses).
10. Journalism minor: COM 342 is both required and in the "one from" list.
11. Psychology BS: the course list equals the BA (10.5) but the total says 12.5; cognates add to 4 against "three".
12. Physics BA: three cognates listed, total says 2.
13. Education Studies cognate printed "PSY 11" (PSY 111?). Communication Sports and Media first course "2212" (COM 212?).
14. Asian Studies minor: "at least five course units" with at most two per department and three departments.
15. Gender Studies minor: GNDS 111 plus "at least five units" against a stated total of five.
24. Social Justice Leadership Program (certificate): requires "SJ 161, 257, 402 and 403", but the course listings have
    SJ 161, SJ 257 and SJ 412, and no SJ 402 or 403. Is SJ 412 one of the required courses (replacing 402/403) or an
    elective? HCplanner plans the certificate with SJ 402 and 403 as printed (1 unit each, flagged) and offers SJ 412 as
    the SJ-prefix elective. Also: is the paid internship SJ 257 or something extra?

## E. Requirements the catalogue leaves open

16. **Music major, "three others from 218, 325, one course credit in major applied area, or one course credit in
    ensembles":** can the applied or ensemble credit be used twice? HCplanner: MUS 218 + MUS 325 + one lesson credit.
17. **Secondary certification names PSY 244** (p.92) while the major allows PSY 244 or 247 (p.93). HCplanner: licensure
    plans require PSY 244 (since Nov 30, 2026; before that the rule was only a note that did not print, and some
    plans showed PSY 247).
18. **EDU 403 is "done in conjunction with student teaching"** (4.5 units that term): does it need overload approval?
    And when do no-licence Elementary students take it (their track lists EDU 403 but has no student teaching)?
19. **Medieval-Renaissance major and minor** refer to "the list below", but no list is printed. HCplanner: unnamed courses.
20. **International Studies:** which economics courses have "an emphasis in international economics", and which
    anthropology courses are "area studies" courses? HCplanner: ECO 333/337 and ANTH 233/238/242/243 (its reading).
21. **Environmental Geology track "(496)"** has no prefix. HCplanner: ENV 496 (its listing says it is only for this track).
22. **BS students and second majors:** p.8 bars a BS student from two majors, p.12 allows BA/BS dual degrees. HCplanner (Dec 3 2026): plans two BA majors and refuses a second major when either is a BS.
    HCplanner plans one major only.
25. **Mild Interventions dual licence with Secondary or P-12 licensure** (p.92): its course list does not repeat the
    certification courses EDU 312 and EDU 499. Are they still required? HCplanner: keeps both.
26. **"The science of reading courses"** that secondary Mild Interventions candidates must complete (p.92): which
    courses? HCplanner: EDU 241 (the only course titled Science of Reading), already in the major.
27. **PHI 351 "May be taken junior or senior year"**: is it closed to first-years and sophomores? HCplanner: Year 3 or
    later (same as PHY 301 and MAT 461, "Open to junior and senior ...").
28. **Social Justice Leadership certificate courses shared with other programs:** may a certificate course also count
    toward the major, a minor or the Core? Catalogue p.12 requires courses used for no other program (7 for a major, 3
    for a minor) but names majors and minors only: is the certificate "another program" there? HCplanner: yes for the
    major and minors; for the Core only when double counting with the Core is allowed (the same rule as minors).
29. **Social Justice Leadership elective lists** name HIS 361 Genocide and SOC 229 Environmental Sociology, which have no
    2026-27 course description; "TTHS 239" is read as THS 239. HCplanner keeps them but uses them only if nothing else
    fits. SOC/THS 235 and 236 are printed under Sociology: do they count as Sociology or Theological Studies for "two
    different departments"?
30. **Elementary Education: second major or minor** (p.93 vs p.91). p.93 waives the minor for a second major or the
    Teaching Diverse Learners Program; p.91 names only an approved content-area minor or the mild interventions
    coursework for licensure. Which minors are approved (the catalogue points to advising sheets)? HCplanner: asks the
    student to confirm the chosen minor with the Education Department.
31. **Teaching Diverse Learners with no teaching licence** (p.92): may an Elementary major with no licence take the
    Teaching Diverse Learners courses in place of the minor? HCplanner: offers the version, with a note.
32. **Secondary methods courses** (p.97): which 33X course does a Theatre (P-12) candidate take (none is titled for
    Theatre)? EDU 334 World Languages' description is the phonics text of EDU 341 (misprint). Which licensure subject
    list applies, p.93 or the approved-programs list on p.194 (which adds Latin)? HCplanner: shows one 33X course as an
    example and lists the subject-to-course match in the plan.
33. **Mild Interventions plans**: should EDU 252 and EDU 255 come before integrated student teaching (EDU 458)? Decision
    Point 2 names only the 300-level methods courses. HCplanner: allows them after, with a note.
34. **Latin major** (p.137): does each repeat of LAT 321 or LAT 324 count as one of the "Four 300-level LAT courses"?
    May LAT 360 or 370 count? (p.15: an ordinary repeat counts for one unit at most.) HCplanner: LAT 321 and LAT 324
    twice each (avoids LAT 320, offered every third year).
35. **Environmental Science field course** (p.109): HCplanner reads "at least one field course" as a condition on the
    listed geology courses (the track totals 7.25, 4 and 4 leave no room for a separate course). Confirm.

36. **Business, Technology & Design Management** (p.69): ENGR 101 is a 0.5-unit course among the six choices (choose three); with it the track adds to 12.5, not the printed "Total of 13 units". Does 12.5 meet the total, or must the three choices add to 3 units? HCplanner allows ENGR 101 and the totals test records the 0.5 difference.

37. **Classics: Archaeology and History** (p.76): the listed courses add to 10.5 (CLA 401 is 0.5, CLA 499 is 1) but the total says 11.5 major courses. Which is right? HCplanner follows the list. (The Language and Literature total, 9.5, matches its list only if CLA 499 is 1 unit; HCplanner now uses 1.)

38. **Health and Movement Studies** (p.125): "any two of the following: PSY 231, 300-level KIP course, 300-level HMS course". May both be KIP (or both HMS) courses, or must they be two different items? HCplanner allows any two and prints a note (independent judge, Dec 1: wording leans to two different items).

39. **Art and Design drawing sequence** (p.58; for the Art department): ARTD 126 is required on its own and is also the first course of the drawing sequence (126, 226, 326). How does a drawing student reach "Total of 12.5 major courses"? HCplanner does not plan the drawing sequence and prints a note.

40. **Environmental Studies minor** (p.110): "three electives from at least two different academic divisions". What are Hanover's academic divisions, and which division is each of ANTH, BIO, BUSN, ECO, ENG, GEO, PHI, PLS in? HCplanner checks two departments and prints a note.

41. **CHE 311 and CHE 312 prerequisites** (pp.73-75): they name PHY 185 (algebra-based), but the Chemistry majors accept PHY 185 or PHY 186 (calculus-based), and the two cannot both be taken. Does PHY 186 satisfy CHE 311/312? HCplanner accepts either; read literally, a Chemistry major could not add the Physics minor (every 300-level physics course needs PHY 186).

42. **BIO 161 for a student who starts planning after Fall** (pp.65-67): BIO 161 is "open only to first-year students" and
    the 2026-27 schedule runs it only in Fall, so a first-year who decides on Biology (or Psychology, Kinesiology...) in
    Winter cannot take it in Year 1. May such a student take it in Year 2? HCplanner: plans it in Year 2 Fall with a LATE
    note telling the student to ask the department (found Dec 1, 2026).

## F. Data the planner needs (not wording questions)

23. ~~Which term each course is actually offered~~ **Answered Dec 1, 2026:** the Registrar's 2025-26 and 2026-27 course
    schedules (2026-27 final), supplied by Agust; see `data/2026-27/rulings.md` and `data/2026-27/schedule.json`.

## G. Questions for departments (not the Registrar)

From the requirement review of Dec 2, 2026 (`docs/slot-review-2026-12-02.md`). Each prints in the plans it affects.

43. **Psychology BS** (p.156): the requirement line says "162 or 164", but its own total (12.5 major courses) and the
    department site point to both PSY 162 and PSY 164. HCplanner: one, as printed, with a note.
44. **Psychology BA biology cognate** (p.156): "BIO 165 or some other Biology course with animal emphasis". Which
    courses count besides BIO 165 and BIO 161 (the department page lists both)? HCplanner: accepts those two; any other
    needs the department's approval (note printed).
45. **Physics after algebra-based Physics I** (p.151, PHY 162 entry): the Physics major requires PHY 162, but PHY 162
    is "not open to students with prior credit in Phy 161". Does PHY 161 count in its place? HCplanner: plans PHY 162
    with a CATALOGUE CONFLICT note.
46. **Secondary Education without a teaching licence** (p.93): every version of the major includes student teaching,
    though the catalogue calls those courses electives "for those students wishing to obtain certification". Is there a
    non-licence Secondary Education major, or is that Education Studies? HCplanner: student teaching in every version.
47. **Music BA "three others"** (p.142): "three others from 218, 325, one course credit in major applied area, or one
    course credit in ensembles". HCplanner reads the required lessons and ensemble terms as supplying two of the three, so
    it adds one of MUS 218 or 325 (changed Dec 2, 2026; before, both). Confirm.
48. **Health and Movement Studies** (p.125): may a 300-level internship, special topics or directed study course count as
    one of "any two" 300-level KIP or HMS courses? HCplanner: plans regular courses and says these may count (see also 38).
49. **BUSN 328 term** (Business): the catalogue says "Offered in Spring Term", but the Registrar schedule shows it ran in
    Winter 2025-26 and is not on the 2026-27 schedule. Which term, and how often? HCplanner: follows the catalogue (Spring/May)
    and flags the year as an estimate. Found by a blind review, Dec 3 2026.
50. **Environmental Science double majors** (Environmental Science): p.108 bars a double major with "a correlated Environmental Science
    track" but names only Chemistry or Geology with Geochemistry. Which other pairs are barred? HCplanner: also refuses Biology with
    Environmental Biology, Geology with Environmental Geology and Physics with Geophysics (data/2026-27/double-majors.json); every other
    pair is allowed if each major keeps 7 courses of its own. Added Dec 3 2026 with the second-major feature.

51. **Varsity sport credit and the Core's Health and Wellness** (pp.52-53, 123): p.123 says one year of a varsity sport earns a
    0.25-unit activity credit once the student registers for the sport's HFA course (HFA 028-040). The new Core's Health and
    Wellness list (pp.52-53) names only the fitness activity courses (HFA 043-096) and HF 105, not the varsity courses. Does a varsity
    credit meet Health and Wellness? Every plan with an HFA course now says to ask (added Dec 5 2026, owner: many students are
    athletes).

52. **Engineering BS: language courses back to back** (for the Engineering Program Director and the Modern Languages Department; found Dec 6, 2026):
    on the final 2026-27 schedule every Winter section of SPA 116 meets at the same time as MAT 122 (MWF 2:40-3:50) or PHY 186 (MWF 9:20-10:30),
    and each of those two has one Winter section. A first-year Engineering student with calculus placement who takes MAT 122 and PHY 186 in
    Winter cannot also take SPA 116, so the plan puts SPA 116 in Fall of Year 2. Of 73 programs this is the only one (146 plans: basic math and
    calculus, entering 2026). Questions: (a) Engineering: may PHY 186 move to Winter of Year 2 (ENGR 250 and other courses that need it then
    move too; a test plan with SPA 116 in Year 1 Winter had 5 approval terms and 3 extra-tuition periods, against 6 and 4 now)? Hanover's
    catalogue tells students to build a four-year schedule with the Director. (b) Modern Languages: will a Winter SPA 116 section outside
    those two times be offered, or does another language fit better? HCplanner: keeps physics in Year 1, plans SPA 116 in Year 2 Fall and
    prints "Language courses apart". Later entry years show no clash only because class times after 2026-27 are unknown.

53. **Mathematics major with Statistics minor** (catalogue p.12): the catalogue bars a minor in the same discipline as a major. Do these two programs count as the same discipline? The planner allows the pair with a note asking students to confirm before declaring it.

54. **German Studies major with German minor** (catalogue p.12): do these count as the same discipline for the major/minor prohibition? The planner allows the pair with the same confirmation note.

55. **Nursing with Kinesiology and Integrative Physiology minor**: the KIP 162 and KIP 186 entries say they are not open to students with prior credit in KIP 215 or KIP 230 (exclusions.json). Is this only an order rule, or can both courses never count? Pending clarification, the planner refuses a combination that requires the conflicting pair and names the rule.

56. **Culminating experience for Kinesiology BS and Sports Management BA** (for the two departments; owner decision Dec 18, 2026):
    the catalogue says every major completes a senior culminating experience in the senior year (line ~386), but these two
    requirement sentences do not name it. Kinesiology and Integrative Physiology BS: is it KIP 462 or KIP 471? Sports Management BA:
    is it SMGT 412 (Sports Management Seminar) or SMGT 357? HCplanner: neither is held to the senior year until the department answers;
    the other majors' culminating courses are planned in the final year only.

Already listed above and still open: Medieval-Renaissance list (19), Latin repeats and LAT 320 (34), Environmental
Studies divisions (40), Social Justice SJ 402/403 (16).
