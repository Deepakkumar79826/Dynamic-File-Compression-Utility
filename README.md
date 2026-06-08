# Dynamic File Compression Utility
# 🚀 Dynamic File Compression Utility

A Huffman Coding based File Compression Utility developed using **Python**, **Data Structures & Algorithms**, and **File Handling Concepts**.

This project demonstrates how real-world compression systems reduce file size by assigning shorter binary codes to frequently occurring characters and longer codes to less frequent characters.

---

## 📌 Project Overview

File compression is a fundamental concept used in modern software systems to reduce storage requirements and improve data transfer efficiency.

This project implements the **Huffman Coding Algorithm**, a greedy compression algorithm that generates optimal prefix-free binary codes for characters based on their frequencies.

The utility can:

* Read text files
* Generate character frequency tables
* Build Huffman Trees
* Generate Huffman Codes
* Compress files
* Decompress files
* Calculate compression ratios
* Generate reports

---

## 🎯 Problem Statement

Large files consume significant storage and increase transmission time.

Traditional storage methods assign fixed-length codes to characters, leading to inefficient memory usage.

This project solves the problem by:

* Analyzing character frequencies
* Generating variable-length binary codes
* Reducing storage requirements
* Reconstructing the original file without data loss

---

## ✨ Features

### Compression Features

✅ Character Frequency Analysis

✅ Huffman Tree Construction

✅ Huffman Code Generation

✅ Text File Compression

✅ Lossless Compression

✅ Compression Ratio Calculation

### Decompression Features

✅ File Decoding

✅ Original Content Recovery

✅ Data Integrity Verification

### Reporting Features

✅ Compression Statistics

✅ Huffman Code Display

✅ Output Report Generation

---

## 🏗️ Project Architecture

```text
Input File
    │
    ▼
Read File Content
    │
    ▼
Frequency Calculation
    │
    ▼
Min Heap Construction
    │
    ▼
Huffman Tree Creation
    │
    ▼
Code Generation
    │
    ▼
Compression
    │
    ▼
Compressed File
    │
    ▼
Decompression
    │
    ▼
Recovered Original File
```

---

## 🧠 DSA Concepts Used

### 1. Hash Map (Dictionary)

Used for storing character frequencies.

```python
{
    'a': 10,
    'b': 5,
    'c': 2
}
```

### 2. Min Heap (Priority Queue)

Used to efficiently retrieve the lowest-frequency nodes during Huffman Tree construction.

Operations:

* Insert → O(log n)
* Remove Minimum → O(log n)

### 3. Binary Tree

Huffman Tree is constructed using binary tree nodes.

Each leaf node represents a character.

### 4. Greedy Algorithm

The algorithm repeatedly combines the two least frequent nodes to achieve optimal compression.

### 5. Recursion

Used during Huffman Code generation.

---

## ⚙️ Technologies Used

| Technology    | Purpose               |
| ------------- | --------------------- |
| Python        | Core Development      |
| Heapq         | Priority Queue        |
| Collections   | Frequency Counting    |
| OOP           | Project Structure     |
| File Handling | Reading/Writing Files |
| Git           | Version Control       |
| GitHub        | Project Hosting       |

---

## 📁 Folder Structure

```text
Dynamic-File-Compression-Utility/
│
├── input_files/
│   └── sample.txt
│
├── compressed_files/
│   └── compressed.bin
│
├── decompressed_files/
│   └── decompressed.txt
│
├── outputs/
│   └── report.txt
│
├── images/
│
├── docs/
│
├── src/
│   ├── huffman.py
│   ├── compressor.py
│   └── decompressor.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🔄 Algorithm Workflow

### Step 1: Read Input File

Example:

```text
Data Structures and Algorithms are important.
```

---

### Step 2: Calculate Frequencies

Example:

```text
a → 4
t → 5
e → 2
```

---

### Step 3: Build Min Heap

Characters are inserted based on frequency.

Smallest frequencies receive highest priority.

---

### Step 4: Create Huffman Tree

Repeatedly combine:

```text
Lowest Frequency Node
+
Second Lowest Frequency Node
```

until a single root node remains.

---

### Step 5: Generate Huffman Codes

Example:

```text
A → 0
B → 10
C → 110
D → 111
```

---

### Step 6: Compress File

Replace characters with corresponding binary codes.

---

### Step 7: Decompress File

Decode binary sequence using generated Huffman codes.

---

## ▶️ Installation

### Clone Repository

```bash
git clone https://github.com/your-username/Dynamic-File-Compression-Utility.git
```

```bash
cd Dynamic-File-Compression-Utility
```

---

## 📦 Requirements

Python 3.8+

Check version:

```bash
python --version
```

---

## ▶️ Run Project

### Windows

```bash
python main.py
```

### Linux / macOS

```bash
python3 main.py
```

---

## 📊 Sample Output

```text
===== COMPRESSION REPORT =====

Original Size: 46.00 bytes

Compressed Size: 24.00 bytes

Compression Ratio: 52.17%

===== HUFFMAN CODES =====

'D' -> 0100
'a' -> 11
't' -> 001
...
```

---

## 📈 Time Complexity

### Frequency Table

```text
O(n)
```

### Heap Construction

```text
O(k log k)
```

### Huffman Tree Construction

```text
O(k log k)
```

### Encoding

```text
O(n)
```

### Overall Complexity

```text
O(n log k)
```

Where:

* n = Total Characters
* k = Unique Characters

---

## 💾 Space Complexity

```text
O(k)
```

Used for:

* Frequency Table
* Huffman Tree
* Huffman Codes

---

## 📸 Screenshots

Add the following screenshots:

### Project Structure

```text
images/project-structure.png
```

### Input File

```text
images/input-file.png
```

### Huffman Codes

```text
images/huffman-codes.png
```

### Compression Report

```text
images/compression-report.png
```

### Generated Files

```text
images/generated-files.png
```

### GitHub Repository

```text
images/github-repo.png
```

---

## 🎓 Learning Outcomes

Through this project, I learned:

* Huffman Coding
* Greedy Algorithms
* Priority Queues
* Binary Trees
* File Compression Concepts
* Data Encoding Techniques
* File Handling in Python
* Git & GitHub Workflow
* Software Project Structuring

---

## 🚀 Future Enhancements

* Real Binary Compression
* Drag-and-Drop Interface
* GUI Version (Tkinter/PyQt)
* Multi-file Compression
* ZIP Archive Generation
* Compression Benchmarking
* Unit Testing
* CI/CD Pipeline
* Cloud Storage Integration

---

## 💼 Why This Project Matters

This project demonstrates practical implementation of:

* Data Structures
* Algorithms
* System Design Thinking
* File Processing
* Software Engineering Principles

It serves as a strong portfolio project for:

* Software Developer Roles
* Backend Developer Roles
* Python Developer Roles
* DSA-Focused Interviews
* System Programming Roles

---

## 👨‍💻 Author

**Deepak Kumar**

B.Tech Student | DSA Enthusiast | Python Developer | Software Engineering Learner

If you found this project useful, consider giving it a ⭐ on GitHub.
