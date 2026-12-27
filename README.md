# The lab's copy program

## Set up

1. On the repository page, choose Code, then Download ZIP. Unpack it. In Visual Studio Code, choose File, Open Folder, then Terminal, New Terminal.
2. Type `python3 --version` and `git --version`. You need Python 3.9 or newer. On Windows, always type `py -3` in place of `python3`. If one is missing, get it from python.org or git-scm.com, and open the editor again.
3. Type `python3 -m unittest`. It must end with "OK".
4. Let Git save the first version, one line at a time:

```
git init
git config user.name "Me"
git config user.email "me@example.com"
git add .
git commit -m "The files as I got them"
```

**In the browser instead:** choose Code, Codespaces, Create codespace on main. Do only step 3 there. You need a free GitHub account. The free hours have a monthly limit, so stop the codespace when you finish.

Do not open the CSV files yet.

## The commands

Make a copy, then score it:

```
python3 export_records.py measurements.csv copy.csv
python3 score.py measurements.csv copy.csv
```

The same for part 3:

```
python3 export_records.py part_3/more_measurements.csv copy_2.csv
python3 score.py part_3/more_measurements.csv copy_2.csv
```

Run only your tests, then all tests:

```
python3 -m unittest test_mine
python3 -m unittest
```

Show the lowest and the highest reading:

```
python3 summary_readings.py measurements.csv
```

Save your work, with your own words between the quotes:

```
git add .
git commit -m "Why I changed it"
```

The lab and its people are made up.
