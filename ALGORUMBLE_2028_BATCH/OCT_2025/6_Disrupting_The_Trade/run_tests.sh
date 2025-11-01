#!/bin/bash
# ============================================
# 🚀 Run All Test Cases for Problem F: Disrupting The Trade
# ============================================

set -e

INPUT_DIR="input"
OUTPUT_DIR="output"
SOLUTION="solution.cpp"
EXEC="./solution"

echo "🔧 Compiling $SOLUTION..."
g++ -std=c++17 -O2 "$SOLUTION" -o "$EXEC"
echo "✅ Compilation successful!"
echo
echo "🔍 Running all test cases for Disrupting The Trade..."

passed=0
total=0

for input_file in $INPUT_DIR/input*.txt; do
    test_name=$(basename "$input_file")
    test_num=${test_name//[^0-9]/}
    output_file="$OUTPUT_DIR/output${test_num}.txt"
    temp_out="temp_output.txt"

    if [ ! -f "$output_file" ]; then
        echo "⚠️ Missing expected output for test case $test_num!"
        continue
    fi

    "$EXEC" < "$input_file" > "$temp_out"

    if diff -w -B "$temp_out" "$output_file" >/dev/null; then
        echo "✅ Test case ${test_num}: Passed"
        ((passed++))
    else
        echo "❌ Test case ${test_num}: Failed"
        echo "Expected:"
        cat "$output_file"
        echo "Got:"
        cat "$temp_out"
    fi
    ((total++))
done

rm -f temp_output.txt

echo
echo "============================================"
echo "Summary: $passed / $total test cases passed ✅"
echo "============================================"