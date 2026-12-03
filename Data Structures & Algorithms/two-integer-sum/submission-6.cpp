class Solution {
public:
    vector<int> twoSum(vector<int>& nums, int target) {
        int l = 0; 
        int r = 1;
        while (r < nums.size() and l < nums.size()){
            if (nums[l] + nums[r] == target){
                return {l,r};
            }
            else r++;
            if (r == nums.size()){
                l++;
                r = l + 1;
            }
        }
        return {};
    }
};
