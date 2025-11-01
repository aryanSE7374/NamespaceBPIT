#!/bin/bash

echo "⚔️ Running all test cases for Problem H: King of Mirzapur..."

# Compile solution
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

    ./solution < "$input" > "$actual"

    # Use diff ignoring trailing spaces
    if diff -wB "$expected" "$actual" > /dev/null; then
        echo "✅ Test case $i: Passed"
        ((passed++))
    else
        echo "❌ Test case $i: Failed"
        echo "Input:"
        cat "$input"
        echo "Expected:"
        cat "$expected"
        echo "Got:"
        cat "$actual"
        echo "--------------------------"
    fi
done

echo ""
echo "Summary: $passed / $total test cases passed ✅"
rm -f temp_output.txt solution