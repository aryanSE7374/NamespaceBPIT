#include<bits/stdc++.h>
using namespace std;

class Solution {
public:
    bool partitionArray(vector<int>& nums, int k) {
        int n = nums.size();
        if(n%k!=0) return false; // no partition possible
        unordered_map<int , int> freq;
        for(int num : nums){
            freq[num]++;
            if(freq[num]>n/k) return false; // asuumed that we are assigning atmost one element to a group
        }
        return true;
    }
};
