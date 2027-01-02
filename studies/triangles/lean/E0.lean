import TenData
namespace PrimeLight.Extension
def partE0 := decode (include_str "../data/E0.txt")
theorem okE0 : partE0.all testTen = true := by native_decide
end PrimeLight.Extension
