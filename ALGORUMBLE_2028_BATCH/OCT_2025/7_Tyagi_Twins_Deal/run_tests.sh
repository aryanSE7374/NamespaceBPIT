#!/bin/bash

# ==========================================================
# 🚚 Problem G: The Tyagi Twins' Deal — Test Runner Script
# ==========================================================

# Colors
GREEN="\033[1;32m"
RED="\033[1;31m"
YELLOW="\033[1;33m"
RESET="\033[0m"

echo -e "${YELLOW}🚀 Compiling solution.cpp...${RESET}"
g++ -std=c++17 -O2 -o solution solution.cpp
if [ $? -ne 0 ]; then
    echo -e "${RED}❌ Compilation failed. Exiting.${RESET}"
    exit 1
fi
echo -e "${GREEN}✅ Compilation successful!${RESET}\n"

# Test summary
passed=0
total=60
failed_cases=()

# Iterate through all test cases
for i in $(seq -w 0 $((total - 1))); do
    input="input/input$i.txt"
    expected="output/output$i.txt"
    actual="temp_output.txt"

    # Run solution on current input
    ./solution < "$input" > "$actual"

    # Compare output
    if diff -q "$expected" "$actual" > /dev/null; then
        echo -e "${GREEN}✅ Test case $i: Passed${RESET}"
        ((passed++))
    else
        echo -e "${RED}❌ Test case $i: Failed${RESET}"
        echo "Input:"
        cat "$input"
        echo -e "\nExpected:"
        cat "$expected"
        echo -e "\nGot:"
        cat "$actual"
        echo "--------------------------"
        failed_cases+=("$i")
    fi
done

# Summary
echo ""
if [ $passed -eq $total ]; then
    echo -e "${GREEN}🎉 All $total test cases passed!${RESET}"
else
    echo -e "${YELLOW}Summary:${RESET} $passed / $total test cases passed ✅"
    echo -e "${RED}Failed cases:${RESET} ${failed_cases[*]}"
fi

# Cleanup
rm -f temp_output.txt solution