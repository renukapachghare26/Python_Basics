#creates an empty string
students = []

#appending into lists
students.append("Atharva")
students.append("Diya")
students.append("Kabir")
print(students)
print(f"Total number of quantities in students: {len(students)}")





# --- dicts (safe lookups, updates, merges) ---
scores = {"Atharva": 88, "Diya": 94, "Kabir": 79}
print("Meera:", scores.get("Meera", "not enrolled"))

scores["Meera"] = 91
scores["Kabir"] = 84
scores |= {"Rohan": 87, "Diya": 96}  # Diya gets bumped to 96
print("Updated scores:", scores)

removed = scores.pop("Atharva", None)
print("Removed Atharva:", removed)

for name, pts in scores.items():
    print(f"  {name} -> {pts}")

ananya_pts = scores.setdefault("Ananya", 80)
student_records = {
    "S101": {"name": "Diya", "marks": {"math": 96, "cs": 92}},
}
print("Ananya:", ananya_pts, "| Diya CS:", student_records["S101"]["marks"]["cs"])


# --- indexing (strings, lists, tuples, bounds check) ---
roster = ["Atharva", "Diya", "Kabir", "Meera", "Rohan"]
print(roster[0], roster[2], roster[-1], roster[-2])

course = "PY-101"
grades = ("A", "A+", "B+", "A")
print(course[0], course[-1], grades[1])

check_idx = 10
if -len(roster) <= check_idx < len(roster):
    print(roster[check_idx])
else:
    print(f"Index {check_idx} is out of range")

roster[-1] = "Zoya"
matrix = [["Atharva", 88], ["Diya", 94], ["Kabir", 79]]
matrix[-1][0] = roster[-1]
print("Matrix check:", matrix[1][1], matrix[-1][0])


# --- slicing (copies, steps, in-place edits) ---
nums = [72, 78, 84, 88, 91, 95, 99]
print("Slices:", nums[2:5], nums[3:], nums[:3])
print("Step / rev:", nums[::2], nums[::-1])

batch_tag = "BATCH-2026-PY"
print("Tag:", batch_tag[6:10], batch_tag[::-1])

nums[2:4] = [85, 90]
nums_backup = nums[:]
electives = ("Math", "CS", "Bio", "Chem")
print("After edit:", nums, nums_backup, electives[-2:])


# --- methods (return values vs mutating in place) ---
raw_name = "  atharva sharma  "
clean_name = raw_name.strip().title().replace("Sharma", "Kulkarni")
topics = "Math,Physics,CS".split(",")
print("Name & topics:", clean_name, topics)

marks = [88, 74, 95, 88, 62]
marks.append(91)
marks.extend([80, 74])
c88 = marks.count(88)
first_74 = marks.index(74)
last_mark = marks.pop()
ordered_copy = sorted(marks)
marks.sort()
print("Marks:", c88, first_74, last_mark, ordered_copy, marks)

profile = {"name": "Diya", "role": "lead"}
cohort = profile.setdefault("cohort", "2026")
profile.update({"role": "mentor"})
missing = profile.pop("missing", None)
print("Profile:", cohort, missing, profile)

set_a = {1, 2, 3}
set_b = {3, 4}
set_a.add(4)
set_a.discard(99)
print("Sets:", set_a & set_b, set_a)


# --- nested structures & deepcopy ---
classroom = {
    "Atharva": {"scores": [88, 92], "clubs": {"python"}},
    "Diya": {"scores": [95, 91], "clubs": {"python", "robotics"}},
}
_ = classroom.get("Kabir", {})
classroom["Kabir"] = {"scores": [80], "clubs": {"robotics"}}
classroom["Diya"]["scores"].append(96)
classroom["Atharva"]["clubs"].add("debate")

snap = copy.deepcopy(classroom)
snap["Diya"]["scores"].append(100)  # shouldn't touch classroom

for student, info in classroom.items():
    avg = sum(info["scores"]) / len(info["scores"])
    print(f"{student}: avg {avg:.2f}, clubs {sorted(info['clubs'])}")


# --- comprehensions ---
raw_scores = [45, 78, 92, 61, 88, 34, 95]
bonus_passes = [s + 5 for s in raw_scores if s >= 60]
status = ["Pass" if s >= 60 else "Retake" for s in raw_scores]

raw_tags = [" Python ", "ml", "PYTHON", "Data", " ml "]
clean_tags = {t.strip().lower() for t in raw_tags}

names = ["Atharva", "Diya", "Kabir"]
totals = [88, 94, 79]
score_map = {n: t for n, t in zip(names, totals)}
honors = {n: pts for n, pts in score_map.items() if pts >= 90}

batches = [["Atharva", "Diya"], ["Kabir", "Meera"], ["Rohan"]]
flat_names = [person for group in batches for person in group]

print("Comp results:", bonus_passes, status, clean_tags, score_map, honors, flat_names)


# 21. nested dict safe write (avoid KeyError on missing group)
groups = {"alpha": {"members": ["Atharva"]}}
groups.setdefault("beta", {"members": []})["members"].append("Diya")

# 22. list comp with filter
raw_nums = [12, 5, 19, 8, 24, 3, 15]
big_even = [n for n in raw_nums if n >= 10 and n % 2 == 0]



# 23. inline conditional in comp
pass_flags = ["pass" if s >= 60 else "retry" for s in [55, 72, 60, 41, 88]]

# 24. set comp for cleanup
raw_courses = [" py ", "ML", "Py", " sql", "SQL "]
clean_courses = {c.strip().lower() for c in raw_courses}

# 25. dict comp from paired lists
students = ["Atharva", "Diya", "Kabir"]
scores = [88, 95, 79]
gradebook = {name: pts for name, pts in zip(students, scores)}

# 26. filter a dict with a comp
honors = {name: pts for name, pts in gradebook.items() if pts >= 90}

# 27. flatten 2d list
rows = [["a1", "a2"], ["b1"], ["c1", "c2", "c3"]]
flat_rows = [item for row in rows for item in row]

# 28. transpose small matrix via zip
matrix = [[1, 2, 3], [4, 5, 6]]
transposed = [list(col) for col in zip(*matrix)]

# 29. tuple unpacking with star
first, *middle, last = [10, 20, 30, 40, 50]

# 30. swap two vars without temp
left, right = "draft", "final"
left, right = right, left



# 31. frozenset as dict key (coord/pair lookup)
pair_weights = {frozenset({"py", "sql"}): 0.85, frozenset({"ml", "py"}): 0.92}
weight = pair_weights[frozenset({"sql", "py"})]

# 32. deep vs shallow check on nested list
base_board = [[0, 0], [0, 0]]
shallow_board = base_board[:]
deep_board = copy.deepcopy(base_board)
shallow_board[0][1] = 1  # leaks into base_board
deep_board[1][1] = 9     # stays isolated

# 33. slice step for alternating picks
stream = ["t0", "t1", "t2", "t3", "t4", "t5"]
odds_only = stream[1::2]

# 34. replace a range in place with different length
items = [1, 2, 3, 4, 5]
items[1:4] = [99]  # shrinks list to [1, 99, 5]

# 35. negative index guard helper-style check
names = ["Atharva", "Diya", "Kabir"]
target_idx = -4
safe_name = names[target_idx] if -len(names) <= target_idx < len(names) else None

# 36. count occurrences without manual loop counter
votes = ["yes", "no", "yes", "yes", "no"]
yes_votes = votes.count("yes")

# 37. merge dicts keeping first value on clash
defaults = {"theme": "light", "limit": 20}
overrides = {"theme": "dark", "sort": "asc"}
merged_keep_old = defaults | overrides
merged_keep_new = overrides | defaults

# 38. invert a 1-to-1 mapping
code_to_name = {"S1": "Atharva", "S2": "Diya", "S3": "Kabir"}
name_to_code = {v: k for k, v in code_to_name.items()}

# 39. deduplicate while keeping order
raw_queue = ["Diya", "Kabir", "Diya", "Meera", "Kabir"]
ordered_unique = list(dict.fromkeys(raw_queue))

# 40. quick sanity printout
print(
    len(groups["beta"]["members"]),
    big_even,
    pass_flags,
    clean_courses,
    honors,
    flat_rows,
    transposed,
    first,
    middle,
    last,
    left,
    right,
    weight,
    base_board,
    deep_board,
    odds_only,
    items,
    safe_name,
    yes_votes,
    merged_keep_old["theme"],
    merged_keep_new["theme"],
    name_to_code,
    ordered_unique,
)