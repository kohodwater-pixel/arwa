# Wonder Car — year-end packages (v01, 2026-12-22)
Five posts, 1080 × 1350 and @2x 2160 × 2700, PNG + HTML. One grid and one car position; only the package name, the red zones and the tier marker change.

Copy: «عروض نهاية العام» + «باقة العازل الحراري» / «الباقة الاقتصادية» / «الباقة الفضية» / «الباقة الذهبية» / «الباقة الماسية» + logo. Nothing else.

| Post | Red zones |
|---|---|
| thermal | all glass, headlamps, tail lamp |
| economy | glass, headlamps, mirrors, door handles, door edges |
| silver | glass, bumper, front part of bonnet and wings, mirrors, handles |
| gold | bonnet, front wings, bumper, mirrors, handles (glass stays dark) |
| diamond | whole painted body, mirrors, handles, glass (lamps, grille, wheels, lower sill stay as they are) |

- Zones are hand-placed polygons in `_work/zones.py` (source-photo pixels). The red is a tone map of the photo's own light and dark, not a flat fill or a CSS blend, so reflections and shut lines remain.
- The car silhouette was rebuilt for this set: the offer-wash-18 v02 cutout had checker specks on the roof and a hole in the right bumper trim.
- Tier marker: the logo's three bars, small, in red / silver / gold / icy white.
- Type: Cairo (SIL OFL). Thermal name is set at 142 px against 158 px on the others, to stay inside the margins.
- Rebuild: `python3 _work/zones.py && python3 _work/build.py && node _work/render.cjs && python3 _work/check.py`.
- From the reference set: package names and covered zones only.
- ASSUMPTION: Wonder Car offers these five packages with these zones.
