class Solution {
public:
    bool isAnagram(string s, string t) {
        unordered_map<char, int> dict = {};
        unordered_map<char, int> d = {};
        for (char c : s){
            dict[c] += 1;
        }
        for (char c : t){
            d[c] += 1;
        }
        return d == dict;
    }
};
