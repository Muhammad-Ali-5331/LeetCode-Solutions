#include <bits/stdc++.h>
using namespace std;
#define all(x) (x).begin(), (x).end() //Forward traversal
class Solution {
public:
    long long maxProduct(vector<int>& nums) {
        vector<pair<int,int>> arr;
        for (int val: nums){arr.push_back({abs(val),val});}
        sort(all(arr), greater<pair<int,int>>());
        long long tenP = 1e5;
        long long res = 1LL*arr[0].second * 1LL*arr[1].second;
        return res * tenP * (res>=0 ? 1 : -1);
    }
};