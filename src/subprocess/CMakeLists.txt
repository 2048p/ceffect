# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

# CEF launches this for its renderer, GPU... processes, otherwise it would
# launch python.exe again.
include(cefpy_subprocess_${CEF_OS}.cmake)
