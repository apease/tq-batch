# Contradiction found by tq_batch.py

Prover **E** proved the test question `/home/apease/workspace/sumo/tests/TQG20.kif.tq` (source `sumo`) with a proof that does **not** use the negated conjecture: the axioms given to the prover are inconsistent on their own.  The batch was halted.

Task: find which axioms (SUMO files, or the project's own .kif files) are inconsistent with each other, decide which one is wrong, and propose a fix (a corrected axiom, or a corrected test).  The proof below lists every axiom it uses with its source file and line.

## Reproduce

```bash
/home/apease/workspace/sigma-rs/target/release/sumo -q --ugly --db /home/apease/workspace/tq-batch/cache/7f74fbf683402625.lmdb test --backend e --lang fof --timeout 60 --eprover /home/apease/Programs/E/PROVER/eprover /home/apease/workspace/sumo/tests/TQG20.kif.tq
```

The database was built from these files, in this order:

```
/home/apease/workspace/sumo/Merge.kif
/home/apease/workspace/sumo/english_format.kif
/home/apease/workspace/sumo/Mid-level-ontology.kif
/home/apease/workspace/sumo/ArabicCulture.kif
/home/apease/workspace/sumo/Anatomy.kif
/home/apease/workspace/sumo/arteries.kif
/home/apease/workspace/sumo/Biography.kif
/home/apease/workspace/sumo/Cars.kif
/home/apease/workspace/sumo/Catalog.kif
/home/apease/workspace/sumo/Communications.kif
/home/apease/workspace/sumo/ComputerInput.kif
/home/apease/workspace/sumo/ComputingBrands.kif
/home/apease/workspace/sumo/CountriesAndRegions.kif
/home/apease/.sigmakee/KBs/development/DimensioningAmenities.kif
/home/apease/workspace/sumo/Dining.kif
/home/apease/workspace/sumo/Economy.kif
/home/apease/workspace/sumo/emotion.kif
/home/apease/workspace/sumo/engineering.kif
/home/apease/workspace/sumo/Facebook.kif
/home/apease/workspace/sumo/domainEnglishFormat.kif
/home/apease/workspace/sumo/FinancialOntology.kif
/home/apease/workspace/sumo/Food.kif
/home/apease/workspace/sumo/Geography.kif
/home/apease/workspace/sumo/Government.kif
/home/apease/workspace/sumo/Hotel.kif
/home/apease/workspace/sumo/HouseholdAppliances.kif
/home/apease/workspace/sumo/Justice.kif
/home/apease/workspace/sumo/Languages.kif
/home/apease/workspace/sumo/Law.kif
/home/apease/.sigmakee/KBs/development/LinkedInDegrees.kif
/home/apease/workspace/sumo/Media.kif
/home/apease/workspace/sumo/Medicine.kif
/home/apease/workspace/sumo/MilitaryDevices.kif
/home/apease/workspace/sumo/Military.kif
/home/apease/workspace/sumo/MilitaryPersons.kif
/home/apease/workspace/sumo/MilitaryProcesses.kif
/home/apease/workspace/sumo/Music.kif
/home/apease/workspace/sumo/Muscles.kif
/home/apease/workspace/sumo/naics.kif
/home/apease/.sigmakee/KBs/development/Offers.kif
/home/apease/workspace/sumo/People.kif
/home/apease/workspace/sumo/pictureList.kif
/home/apease/workspace/sumo/pictureList-ImageNet.kif
/home/apease/workspace/sumo/QoSontology.kif
/home/apease/.sigmakee/KBs/development/Robot.kif
/home/apease/workspace/sumo/Sports.kif
/home/apease/.sigmakee/KBs/development/Society.kif
/home/apease/workspace/sumo/TransnationalIssues.kif
/home/apease/workspace/sumo/Transportation.kif
/home/apease/workspace/sumo/TransportDetail.kif
/home/apease/.sigmakee/KBs/development/TravelPolicies.kif
/home/apease/workspace/sumo/UXExperimentalTerms.kif
/home/apease/workspace/sumo/VirusProteinAndCellPart.kif
/home/apease/workspace/sumo/Weather.kif
/home/apease/workspace/sumo/WMD.kif
/home/apease/workspace/sumo/WorldAirports.kif
```

## Axioms the proof cites

None with a source line: the proof's axioms are the test question's own assertions or axioms Sigma-rs derives itself (e.g. from subrelation).

## The test question

```lisp
(note TQG20)  ;; boolean version
(category general)

(minLang tff)

(equal Value20-1 (AdditionFn 3.0 5.0))

(equal Value20-2 (AdditionFn 4.0 4.0))

(query (equal Value20-2 Value20-1))

(answer yes)

;; Answer 1. [yes]

;; 1. 	(not
;;     (equal Value20-2 Value20-1))	[Negated Query]	
;; 2. 	(not
;;     (equal Value20-2 Value20-1))	1 	
;; 3. 	(equal Value20-2
;;     (AdditionFn 4 4))	[KB]	
;; 4. 	(equal Value20-2
;;     (AdditionFn 4 4))	3 	
;; 5. 	(not
;;     (equal Value20-1 8))	2 4 	
;; 6. 	(equal Value20-1
;;     (AdditionFn 3 5))	[KB]	
;; 7. 	(equal Value20-1
;;     (AdditionFn 3 5))	6 	
;; 8. 	True	5 7
```

## The proof (prover output)

```
Proof:

Proof (SUO-KIF):
    1. [sr]
        False

Test Summary: 1 / 1 passed  (tests 4.11s)
```
