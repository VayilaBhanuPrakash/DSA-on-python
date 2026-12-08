/**
 * @param {number} x
 * @return {boolean}
 */
var isPalindrome = function(x) {
    if(x < 0){
        return false
    }
    let rev = 0
    let temp = x
    while (temp > 0){
        rem = temp % 10
        temp = Math.floor(temp / 10)
        rev = rev * 10 + rem
    }
    return rev == x
    
};