# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes

import cef


def PartialMatch(data: bytes | bytearray, marker: bytes) -> int:
    # Length of the longest end of |data| that's the start of |marker|.
    for size in range(min(len(marker) - 1, len(data)), 0, -1):
        if data.endswith(marker[:size]):
            return size
    return 0


# Inserts |insert| before the first |marker| of a response, as it streams in.
class InsertFilter(cef.CefResponseFilter):
    def __init__(self, marker: bytes, insert: bytes) -> None:
        super().__init__()

        self.marker = marker
        self.insert = insert
        self.inserted = False

        # What's been filtered but didn't fit in |data_out| yet.
        self.pending = bytearray()

        # The end of the input so far, when it could be the start of |marker|.
        self.held = bytearray()

    def InitFilter(self) -> bool:
        return True

    def Filter(
        self,
        data_in: memoryview | None,
        data_in_size: int,
        data_in_read: ctypes.c_size_t,
        data_out: memoryview,
        data_out_size: int,
        data_out_written: ctypes.c_size_t,
    ) -> cef.cef_response_filter_status_t:
        if data_in is not None:
            data_in_read.value = data_in_size
            data = self.held + data_in
            self.held.clear()

            if not self.inserted and (index := data.find(self.marker)) >= 0:
                data[index:index] = self.insert
                self.inserted = True
            elif not self.inserted and (size := PartialMatch(data, self.marker)):
                # The marker may continue in the next chunk. The input doesn't say
                # when it ends, a document that ends this way loses these bytes.
                self.held = data[-size:]
                del data[-size:]

            self.pending += data

        written = min(len(self.pending), data_out_size)
        data_out[:written] = self.pending[:written]
        del self.pending[:written]
        data_out_written.value = written

        return cef.RESPONSE_FILTER_NEED_MORE_DATA if self.pending else cef.RESPONSE_FILTER_DONE
