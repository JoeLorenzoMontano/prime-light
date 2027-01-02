import TenData
namespace PrimeLight.Extension
def partE5 := decode (include_str "../data/E5.txt")
theorem okE5 : partE5.all testTen = true := by native_decide
end PrimeLight.Extension
