# একই repository-তে এই পূর্ণ release বসাবেন

এটি পূর্ণ project archive, ছোট updater নয়। ১১টি মূল folder, native CST files ও companion data আছে। Simulation পরে করবেন।

## একবারে করুন

1. ZIP **আলাদা জায়গায়** extract করুন।
2. Extract করা `Microwave-and-Antenna-Engineering_Project` folder-এর **ভেতরের সব contents**, hidden `.github` ও `.gitattributes`-সহ, আপনার পুরোনো repository root-এ **copy/merge** করুন। Matching files replace করুন; পুরোনো `.git` directory অক্ষত রাখুন। পুরো পুরোনো project directory delete করবেন না।
3. পুরোনো repository root-এর Git Bash-এ নিচের commands দিন। নতুন extract folder-এ `git init` করবেন না।

```bash
git rm --ignore-unmatch -- MANIFEST.sha256 tools/test_analysis.py
git add .
git --no-pager diff --cached --stat
```

এখানে outdated manifest ও moved test file বাদ যাবে। Native `.cst` বা companion deletion দেখালে commit না করে থামুন। তালিকা ঠিক থাকলে:

```bash
git commit -m "Consolidate antenna project, documentation and regression tests"
git push
```

Remote নতুন commit-এর কারণে push reject হলে থামুন; force push দেবেন না।

## ভবিষ্যতের জন্য

CST-তে খুলতে `.cst` ও matching companion folder পাশাপাশি রাখবেন। উভয় E-shaped directory ইচ্ছাকৃতভাবে রাখা হয়েছে। এগুলো আজ rename/delete করার দরকার নেই।

আপনার কম্পিউটারে latest native model repository snapshot-এর পর বদলে থাকলে সেটির আলাদা backup আগে রাখুন; এই archive প্রকাশিত repository snapshot থেকে তৈরি।

মূল source commit, native-file inventory ও checksums `releases/`-এ আছে। Optional Python checks `QUICK_START_BN.md`-তে দেওয়া আছে। এখনই এগুলো চালানো বা simulation শেষ করা project জমা দেওয়ার পূর্বশর্ত নয়।
