#include<bits/stdc++.h>
using namespace std;

// solution 1 : clear and naive

class Solution {
public:
    int gcd(int a,int b){
        if(b==0) return a;
        else return gcd(b,a%b);
    }
    int gcdOfOddEvenSums(int n) {
        if(n==1)return 1;
        int sumOdd=n*n;
        int sumEven=n*(n+1);
        return gcd(sumOdd,sumEven);
    }
};

//------------------------------------------------------------//

// solution 2 : observation based   

class Solution {
public:
    int gcdOfOddEvenSums(int n) {
        return n;
    }
};


//------------------------------------------------------------//