# প্রথমে এটি পড়ুন

## এখন কী করতে হবে

Project এখন CAD modeling ও simulation setup পর্যায়ে। এখন simulation শেষ করার প্রয়োজন নেই। Native files, drawings, code ও documentation একসঙ্গে সংরক্ষিত আছে।

## পুরোনো repository-তে এই release বসানো

1. ZIP আলাদা folder-এ extract করুন।
2. Extract করা root-এর **ভেতরের contents** আপনার বর্তমান repository root-এ copy/merge করুন। Folder replace করে পুরো directory delete করবেন না; matching files replace করুন।
3. পুরোনো `tools/test_analysis.py` থাকলে সরান—এটি এখন `tests/`-এ আছে। পুরোনো root `MANIFEST.sha256`-ও সরান; release utility নতুন checksum তৈরি করে। নিচের Git commands সেই দুটি obsolete file সরিয়ে দেয়।
4. Native `.cst` ও companion folders delete/rename করবেন না। এই release-এর native files মূল repository snapshot-এর সঙ্গে hash-matched।

আপনার project folder-এর **Git Bash**-এ:

```bash
git rm --ignore-unmatch -- MANIFEST.sha256 tools/test_analysis.py
git add .
git --no-pager diff --cached --stat
```

তালিকা দেখে ঠিক থাকলে:

```bash
git commit -m "Consolidate antenna project documentation, checks and tests"
git push
```

Push rejected বা conflict এলে থামুন। `--force` ব্যবহার করবেন না। Extracted release folder-এর ভেতর নতুন করে `git init` করার প্রয়োজন নেই।

## পরে CST-তে simulation

1. `docs/NATIVE_PROJECTS.md` থেকে model-এর path দেখুন।
2. `.cst` ও একই নামের companion folder পাশাপাশি রাখুন।
3. CST 2019-এ খুলে working copy save করুন।
4. Material, feed contacts ও mesh পরীক্ষা করে solver চালান।
5. Completed run-এর logs/settings ও exported CSV সংরক্ষণ করুন।

## Code পরীক্ষা করতে

Python 3.9+ থাকলে:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
python tools/check_repository.py
python tools/release_checks.py --verify-native
```

এগুলো software/file checks। CST খুলে antenna simulation চালায় না।

## Git-এ files কেন সব রাখা হয়েছে

আপনার পরবর্তী simulation ও result review-এর জন্য saved native companion data রাখা হয়েছে। Existing `Temp/`-ও snapshot-এর অংশ হিসেবে আছে; ভবিষ্যতে cleanup করতে হলে আলাদা verified archive রেখে করবেন। বড় নতুন solver files যোগ করার আগে size পরীক্ষা করুন।
