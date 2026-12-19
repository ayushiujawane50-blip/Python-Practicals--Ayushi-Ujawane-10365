# Unit 4 - Q4.1

from datetime import datetime
from collections import Counter

# Create sample log file
with open("server.log", "w") as f:
    for i in range(20):
        level = ["INFO", "WARNING", "ERROR"][i % 3]
        f.write(f"2026-12-19 10:{i:02d}:00 {level} Server message {i}\n")

# Read log file
with open("server.log", "r") as f:
    lines = f.readlines()

total_lines = len(lines)
total_words = 0
total_chars = 0
count = {"INFO": 0, "WARNING": 0, "ERROR": 0}
words = []

for line in lines:
    total_words += len(line.split())
    total_chars += len(line)

    for level in count:
        if level in line:
            count[level] += 1

    words.extend(line.lower().split())

common = Counter(words).most_common(5)

# Generate report
with open("report.txt", "w") as f:
    f.write("SERVER LOG REPORT\n")
    f.write("-----------------\n")
    f.write("Total lines: " + str(total_lines) + "\n")
    f.write("Total words: " + str(total_words) + "\n")
    f.write("Total characters: " + str(total_chars) + "\n")

    for level, value in count.items():
        f.write(level + ": " + str(value) + "\n")

    f.write("\nTop 5 frequent words:\n")
    for word, freq in common:
        f.write(word + ": " + str(freq) + "\n")

# Append audit log
with open("audit.txt", "a") as f:
    f.write("Executed at: " + str(datetime.now()) + "\n")

print("Total lines:", total_lines)
print("Total words:", total_words)
print("Total characters:", total_chars)
print("Severity count:", count)
print("Top 5 words:", common)
print("Report generated successfully")
