import TenData
namespace PrimeLight.Extension
def partL3 := decode (include_str "../data/L3.txt")
theorem okL3 : partL3.all testTen = true := by native_decide
end PrimeLight.Extension
