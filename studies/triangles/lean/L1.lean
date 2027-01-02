import TenData
namespace PrimeLight.Extension
def partL1 := decode (include_str "../data/L1.txt")
theorem okL1 : partL1.all testTen = true := by native_decide
end PrimeLight.Extension
