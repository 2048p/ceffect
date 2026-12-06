# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# A download manager. Downloads go straight to a folder without asking, and the
# page lists them with their progress, speed and Pause, Resume, Cancel and Show
# buttons. Python starts downloads too, from any URL typed in.
#
# The page and Python talk with plain process messages this time: the renderer
# gives the page a function that sends one to the browser process, and Python
# answers by running JavaScript in the page.
#
#     python -m examples.06_download_manager --download-dir=C:\Temp

