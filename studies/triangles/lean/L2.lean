import TenData
namespace PrimeLight.Extension
def partL2 := decode (include_str "../data/L2.txt")
theorem okL2 : partL2.all testTen = true := by native_decide
end PrimeLight.Extension
