# Coursework evidence

Use these headings to organise your own results and explanations. Replace
bracketed prompts and remove unused prompts. Supplied headings are permitted
reuse; the evidence and explanation must be your own. Refer to short saved
logs rather than pasting entire CI logs.

Staff will not open your private GitHub repository. Save PR pages and CI
runs as PDFs or screenshots, with short log excerpts, in `evidence/` and
give their paths below alongside the URLs.

Complete and commit this file with your other documentation before the final
release checks. Record the final release hash, CI run and fresh-checkout outcome
in the separately submitted `SUBMISSION.txt`, outside the repository, and
submit the final CI run as a separate PDF or screenshot.

## 1. Starting point and Git review

- Starting commit: 
	834fa3f56a278a73c834695157f2cb1a1dfb6321
- Reused lab files, tests and examples: 
	.github/ci.yml from week 7 lab, README.md from week 1 lab has been amended, calculator.py devloped in lab, test_calculator.py developed in lab, check.sh developed in lab
- Feature branch and PR:
	coursework, "PR pending"
- Self-review: 
	Pending step 4

## 2. Test failure, diagnosis and fix

Plan this before fixing the chosen missing requirement or defect. An initially
missing feature is acceptable; retain the test in the final suite.

- Requirement and retained test: [R number, test file/function] 
	R number: 5 and 7
	test file: test_batch_calculator.py
	test function: test_add
- Expected result and actual failure: 
	Expected test to fail, test failed due to notImplementedError 
- Before/fix commits: [hashes]
	Before: e53ab4399a4b6c47dc2d064b3c5e49ac12e2e954
	Fix: e7d00962a8b436e53017314f528799e3148b5ee3
- Failing/passing local runs: [commands, outcomes and saved log paths]
	fail: python3 -m pytest -v > evidence/local-before.txt 2>&1, test failed. evidence/local-before.txt
	pass: python3 -m pytest -v > evidence/local-after.txt 2>&1, test passed, evidence/local-after.txt
- Failing/passing CI runs: [URLs, matching commit hashes and saved files in evidence/]
	fail: https://github.com/f-a-ford/Calculator/actions/runs/46652486255, e53ab4399a4b6c47dc2d064b3c5e49ac12e2e954, evidence/ci-before.png evidence/ci-before.txt
	pass: https://github.com/f-a-ford/Calculator/actions/runs/47132546673, e7d00962a8b436e53017314f528799e3148b5ee3, evidence/ci-after.png evidence/ci-after.txt
- CI diagnosis: [event, runner, job, failed step and useful log message]
	Event: push
	runner: Ubuntu-latest
	Job: tests: Run the tests
	Failed step: test_add
	Log: FAILED test_batch_calculator.py::test_add - NotImplementedError: Complete process_calculation for the coursework
- Cause and implementation fix: 
	Error due to stub function attempting to be tested. Fixed by implementing function functionality

## 3. Repeatable checks and local hook

- Common check script: [path and invocation used locally and in CI]
	Path: ./check.sh
	Invocation: ./check.sh (Same for both local and CI)
- Prerequisites and hook installation: [commands or README reference]
	Detailed in the README
	Path: ./hooks/pre-commit
- Blocked commit attempt: [short transcript, base commit and working-tree state]
	Commands: git add test_batch_calculator.py
		  git commit -m "Adding failing commit"
	Transcript:
		=== Calculator quality gate ===
		{results of quality gate test}
		FAILED test_batch_calculator.py::test_add - AssertionError: assert ('OK', 5.0, '') == ('OK', 4, '')		
	Hash of commit before attempt: ac360b6884130c5d482177948a554ed27f487668
	Uncommitted file changes: test_batch_calculator.py (changed add check result from 5 -> 4)
- Permitted commit after the fix: [short transcript and resulting hash]
	Commands: git add hooks/pre-commit
		  git commit -m "Added pre-commit hook"
	Transcript:
		=== Calculator quality gate ===		
		QUALITY GATE PASSED
		[coursework 1e4bbb4] Add pre-commit hook
		 1 file changed, 23 insertions(+)
		 create mode 100644 hooks/pre-commit
	Commit Hash: 1e4bbb4af2a1f271cc8eecb323c62a0c22430134
- Hook limitations and independent CI checks: [your explanation]
	The hook gives early feedback because it runs every time before a commit happens. This helps to ensure a commit that does not pass the established checks does not get pushed.
	The hook can be disabled by removing it from the .git/hooks directory, or by renaming it. git commit --no-verify will prevent any commit hooks from running.
	Since the hook is not always going to run, the CI must also run the checks to ensure the commit passes. It also allows others to see the error.

The hook may use the same failure case as section 2 or another case. A blocked
commit attempt has no new commit hash; identify its base commit and changes.

## 4. Native and container batch runs

- Native normal/mixed runs: [commands and saved output/diagnostic paths]
	Normal: python3 batch_runner.py data/normal.csv normal.csv, evidence/normal-results.csv
	Mixed: python3 batch_runner.py data/mixed.csv mixed-results.csv, evidence/mixed-results.csv
- Container build/run commands and image tag: [README reference or commands]
- Input/output transfer: [how files enter and leave the container]
- Mixed-run interpretation: [summary, one error and later successful records]
	4 Errors occured successfully, one such error: 2, Error, , DIVISION_BY_ZERO
- Python version and Docker environment: [what you used]
	python: 3.14.4

## 5. Container checks in CI during development

- Checked-out source commit and CI run: [hash, URL and saved file in evidence/]
- Test gate, image build and smoke-test outcomes: [steps and results]
- Smoke fixture and expected-output check: [paths and what is asserted]
- Failure handling: [why failed tests stop the build and wrong output fails CI]

## 6. Reproduction notes

- Checkout tested during development: [commit]
- Documented setup and commands tried: [README reference]
- Outcome and any limitations: [your results]

The final fresh checkout must test the declared release commit. Record its
outcome in `SUBMISSION.txt` after the documentation is committed, CI passes
and the final commit is tagged. Do not create another commit just to insert
that commit's own hash or CI-run URL into this file.
