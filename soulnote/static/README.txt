SoulNote homepage media pack

Folder structure matches the project's existing static tree:
- images/home/moments/
- images/home/posters/
- images/home/sanctuary/
- videos/home/

Original stylized atmospheric artwork (not stock photographs):
moments/
  quiet-within.jpg
  letters-to-tomorrow.jpg
  begin-again.jpg
sanctuary/
  ordinary-beauty.jpg
  quiet-mornings.jpg
  new-beginnings.jpg
posters/
  sanctuary-poster.jpg
videos/home/
  sanctuary-loop.mp4 (if included)

Django static paths:
  {% static 'images/home/moments/quiet-within.jpg' %}
  {% static 'images/home/sanctuary/quiet-mornings.jpg' %}
  {% static 'images/home/posters/sanctuary-poster.jpg' %}
  {% static 'videos/home/sanctuary-loop.mp4' %}

For video backgrounds use muted autoplay loop playsinline and the poster path.
