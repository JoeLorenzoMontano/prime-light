# Animating the first-hit searches

Both animations are silent and use 1080 × 1350 frames at 30 fps. From a clean output directory run the [render script](render.sh) with Bash on Linux. It creates the MP4s in the invoking directory and stops if a destination already exists. Use Python 3.12 with Pillow, SymPy and NumPy, GNU C++17 with OpenMP and FFmpeg with libx264. Set the FONT_ROOT environment variable to the parent folder containing the following font files.

~~~text
dm-mono/DMMono_400Regular.ttf
inter/Inter_400Regular.ttf
inter/Inter_700Bold.ttf
space-grotesk/SpaceGrotesk_700Bold.ttf
~~~

* [First hit](film.py), 51 seconds. The [data builder](data.py) uses the third scale in the [fixed sample](../PLAN.md). The highlighted candidate is sampled three times a second as the boundary advances. The 397 dots are the candidates retained by the cube-root and 997 tests. The first genuine hit is number 129. The second scene uses the first actual radius on each of the 2,048 scales. Positions in the dot array are in draw order and have no geometric meaning. Forecast curves interpolate values at 3,000-unit radius intervals using the [existing model](../../model.md) and order-32 quadrature for the adjusted curve. The individual median comparison uses the [order-64 results](../radius.txt). The last scene illustrates the conjecture in units of the leading median.
* [Grid multiplier](grid.py), 28 seconds. The complex plane uses coordinates $(a,\sqrt3 b)$. The first scene interpolates from the identity to multiplication by $2+3\sqrt{-3}$, a rotation of about 68.95 degrees and an enlargement by $\sqrt{31}$. Only the endpoint is claimed to land on the sublattice. The second shows a [verified point](../../checks/check_scaled.txt) with ten prime readings. The final comparison is schematic. The [proof draft](../../notes/scaled.md) averages independent prime multipliers whose sizes grow. It makes no limiting claim for this single example.
