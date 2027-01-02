import TenData
namespace PrimeLight.Extension
def partL4 := decode (include_str "../data/L4.txt")
theorem okL4 : partL4.all testTen = true := by native_decide
end PrimeLight.Extension
