#include <iostream>
#include <vector>
#include <unordered_map>
using namespace std;

class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target)
    {
        unordered_map<int, int> met;
        for(auto i = 0; i < nums.size(); i++) {
            if(!met.contains(target - nums[i])) {
                met.insert({nums[i], i});
            }else {
                return {met[target-nums[i]], i};
            }
        }
        return {};
    }
};

int main() {
    Solution s;
    vector<int> nums = {2, 7, 11, 15};
    auto a = s.twoSum(nums, 9);
    for (auto i : a) cout << i << " ";
    cout << endl;
    return 0;
}
