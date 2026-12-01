# Questions for the Registrar (rolling list)

Status: **on hold. Not sent; we are not asking the Registrar until further notice (owner, Nov 30, 2026).**
Add new questions at the bottom of the right section. When one is answered, move it to `data/2026-27/rulings.md`
with the answer, who gave it and the date, and change the data or rule it affects.

Each entry: the question, where it comes from, and what HCplanner does until it is answered.

## A. Counting rules

1. **Can a major's courses also count toward the Core?** Plans assume no (the stricter reading). With overlap allowed,
   several heavy majors fit in 35 units; without it, some need more than 35. Source: catalogue p.12 is silent; noted in
   `major-additions.json`. HCplanner: assumes no overlap and shows an "if overlap is allowed" alternative.
2. **Can a minor's courses also count toward the Core?** Same question for minors. HCplanner: assumes yes (catalogue
   p.12 limits sharing only between programs, and the Core is not called a program). Independent reader also flagged it.
3. **42 courses whose Core area differs between the Core list and the course's own description.** List:
   `data/2026-27/core-conflicts-for-registrar.md`. HCplanner: counts the course either way and flags it.

## B. Units not stated in the catalogue

4. **Units of EDU 499, ENV 496, MUS 499, THR 499** (Major Comprehensive Evaluations). HCplanner: 1 unit each, flagged
   in the plan. (CLA 499 = 0.5 and GEO 496 = 0.25 were worked out from program totals: `unit-overrides.json`.)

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
    SJ 161, SJ 257 and SJ 412, and no SJ 402 or 403. HCplanner does not plan the certificate (it needs acceptance into
    the program and is not a major or minor).

## E. Requirements the catalogue leaves open

16. **Music major, "three others from 218, 325, one course credit in major applied area, or one course credit in
    ensembles":** can the applied or ensemble credit be used twice? HCplanner: MUS 218 + MUS 325 + one lesson credit.
17. **Secondary certification names PSY 244** while the major allows PSY 244 or 247. HCplanner: licensure plans take PSY 244.
18. **EDU 403 is "done in conjunction with student teaching"** (4.5 units that term): does it need overload approval?
    And when do no-licence Elementary students take it (their track lists EDU 403 but has no student teaching)?
19. **Medieval-Renaissance major and minor** refer to "the list below", but no list is printed. HCplanner: unnamed courses.
20. **International Studies:** which economics courses have "an emphasis in international economics", and which
    anthropology courses are "area studies" courses? HCplanner: ECO 333/337 and ANTH 233/238/242/243 (its reading).
21. **Environmental Geology track "(496)"** has no prefix. HCplanner: ENV 496 (its listing says it is only for this track).
22. **BS students and second majors:** p.8 bars a BS student from two majors, p.12 allows BA/BS dual degrees.
    HCplanner plans one major only.
25. **Mild Interventions dual licence with Secondary or P-12 licensure** (p.92): its course list does not repeat the
    certification courses EDU 312 and EDU 499. Are they still required? HCplanner: keeps both.
26. **"The science of reading courses"** that secondary Mild Interventions candidates must complete (p.92): which
    courses? HCplanner: EDU 241 (the only course titled Science of Reading), already in the major.
27. **PHI 351 "May be taken junior or senior year"**: is it closed to first-years and sophomores? HCplanner: Year 3 or
    later (same as PHY 301 and MAT 461, "Open to junior and senior ...").
28. **Social Justice Leadership certificate courses shared with other programs:** may a certificate course also count
    toward the major, a minor or the Core? The catalogue is silent. HCplanner: yes for the major and minors; for the
    Core only when double counting with the Core is allowed (the same rule as minors).
29. **Social Justice Leadership elective lists** name HIS 361 Genocide and SOC 229 Environmental Sociology, which have no
    2026-27 listing; "TTHS 239" is read as THS 239. HCplanner plans the other listed courses.

## F. Data the planner needs (not wording questions)

23. **Which term each course is actually offered** (two or three years of class schedules). HCplanner assumes any
    course without a stated term runs in Fall or Winter.
