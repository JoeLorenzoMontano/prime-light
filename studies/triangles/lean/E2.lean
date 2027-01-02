import TenData
namespace PrimeLight.Extension
def partE2 := decode (include_str "../data/E2.txt")
theorem okE2 : partE2.all testTen = true := by native_decide
end PrimeLight.Extension
