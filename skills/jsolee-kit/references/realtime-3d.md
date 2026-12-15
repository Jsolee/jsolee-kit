# A product object in real time

Learned turning rendered gems into live ones, on a SwiftUI app and its landing page. Use it when one object *is* the brand and has to move, break or be touched. For a model that only sits on a page, `blender-by-parts` plus `blender-to-web` is enough.

## Frames or live

Pre-rendered turntables cross-faded in the app read as **stepping**, even at 24 or 32 frames: eyes catch the dissolve. If it moves while someone watches, draw it live. Keep the offline renders for what is small or still (thumbnails, lists, widgets, share images, notifications). The swap also took the art from 33 MB to 8 MB.

## One source of shape

- Export meshes from the same Blender script that renders the stills, so silhouettes match: flat-shaded triangles, a tiny binary format (vertex count, then position, normal and two floats per corner), loaded with one `fetch` or `Data`. No glTF loader, no three.js, SceneKit or RealityKit for one object.
- Keep the stills' camera (same lens, distance, elevation, framing) so live and still land on the same pixels and drop into the same layout.
- Place each object by saying where its still's square goes on the canvas: one multiply on the projection. The layout stays in HTML or SwiftUI.
- Break it ahead of time: cut the mesh into Voronoi pieces (`bmesh.ops.bisect_plane` per neighbour, fill the cut) and flag the inner faces. In the shader those faces glow, so cracks open along real fractures and the pieces fit back exactly.

## Tune in the browser first, then port

Write the material in WebGL2 with a page that shows each offline render beside the live one: reload takes a second, an app build a minute. Then port line by line to Metal. Say in both files that they are twins.

What makes cut glass read as a stone, in order of effect:

1. A dark studio with a few **hard** lamps computed in the shader (rectangles with a small soft edge). A soft gradient environment looks like plastic.
2. A first pass storing the far side's normal and depth; refract in, then out through it, with one extra bounce when trapped.
3. A different index per colour channel (dispersion) and absorption by thickness (Beer-Lambert).
4. A mosaic: a hash of position plus view direction gives facets behind facets that jump as it turns.
5. Bloom from the mipmaps of the HDR target, then a filmic curve. On an XDR phone let the glints go past white (`rgba16Float`, extended linear colour space).
6. Opaque stones are procedural (fbm veins, flecks, view-angle colour), not textures.

Compare the live one against the render and accept that it differs: livelier beats identical.

## The ceremony

Spin that speeds up the longer it is held, a small rise and shake, pieces drifting apart on the haptic ticks with light inside, a push-in, 0.16 s of drawing in, then: a **short** flash (gone in 0.15 s, or it hides the best part), pieces flying with drag and gravity, some toward the camera, a second small set as splinters, and the prize spinning out and settling into its idle turn. Fade a flash before the canvas edges or you see the rectangle.

## On a page

- One signature: the object you act on travels down the page and becomes part of the next thing you do (cut a rook, it lands on its square, you mate with it).
- Pin a scene (`position: sticky` inside a tall section) with its canvas inside. A fixed canvas chasing DOM boxes swims during touch scrolling.
- Few contexts, each drawing only while on screen; cap the pixel count (about 3 million), not just the pixel ratio.
- A pause button (it loops for more than 5 s), stills for no WebGL and for `webglcontextlost`, one static frame for Reduce Motion.
- A skip link to something inside a pinned scene must scroll the scene, not jump to the anchor.
- Check at 1440, 390, every language, reduced motion and with WebGL forced off.

## In a SwiftUI app

- A `UIViewRepresentable` over `CAMetalLayer` with a display link that asks a closure for the scene each frame. State changes swap the closure; nothing re-renders SwiftUI at 120 Hz.
- `.brightness`, `.shadow` and `.saturation` do nothing to a Metal view: put them in the shader. `offset`, `scale` and `opacity` work.
- 60 fps at rest, 120 only for the ceremony. Two pixels per point is enough.
- A sheet leaves the screen behind it running (a full-screen cover does not): pass down a flag to rest it.
- Reduce Motion pauses the loop, so draw on each state change, keep drawing where a finger can turn the object, and don't leave a half-finished state that only animation would have cleared.
- The simulator never runs the device-only paths (memoryless attachments, XDR output). Read them before shipping: a memoryless texture takes `.renderTarget` usage and nothing else. Force the XDR path once in the simulator to see its compositing.
- `simctl recordVideo` shows freezes that are not there. Before chasing one, log the display link's gaps.
