import TenData
namespace PrimeLight.Extension
def partL5 := decode (include_str "../data/L5.txt")
theorem okL5 : partL5.all testTen = true := by native_decide
end PrimeLight.Extension
