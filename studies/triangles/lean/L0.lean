import TenData
namespace PrimeLight.Extension
def partL0 := decode (include_str "../data/L0.txt")
theorem okL0 : partL0.all testTen = true := by native_decide
end PrimeLight.Extension
