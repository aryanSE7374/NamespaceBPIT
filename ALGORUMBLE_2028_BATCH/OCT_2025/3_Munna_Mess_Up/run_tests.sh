#!/bin/bash

echo "🔍 Running all test cases for Munna's Mess-Up..."

# Compile the solution
g++ -std=c++17 -O2 -o solution solution.cpp
if [ $? -ne 0 ]; then
    echo "❌ Compilation failed. Exiting."
    exit 1
fi

passed=0
total=60

for i in $(seq -w 0 59); do
    input="input/input$i.txt"
    expected="output/output$i.txt"
    actual="temp_output.txt"

    if [ ! -f "$input" ] || [ ! -f "$expected" ]; then
        echo "⚠️  Missing input or output file for test case $i. Skipping."
        continue
    fi

    ./solution < "$input" > "$actual"

    if diff -q "$expected" "$actual" > /dev/null; then
        echo "✅ Test case $i: Passed"
        ((passed++))
    else
        echo "❌ Test case $i: Failed"
        echo "Expected:"
        cat "$expected"
        echo "Got:"
        cat "$actual"
        echo ""
    fi
done

echo ""
echo "Summary: $passed / $total test cases passed ✅"

# Cleanup
rm -f temp_output.txt solution