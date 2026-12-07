# Copyright (c) 2026 2048p. All rights reserved. Use of this source code is
# governed by an MIT license that can be found in the LICENSE file.

import ctypes

import cef


def PartialMatch(data: bytes | bytearray, marker: bytes) -> int:
    # Length of the longest end of |data| that's the start of |marker|.
    for match_length in range(min(len(marker) - 1, len(data)), 0, -1):
        if not data.endswith(marker[:match_length]):
            continue

        return match_length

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
        self.Read(data_in, data_in_size, data_in_read)

        written_size = min(len(self.pending), data_out_size)

        data_out[:written_size] = self.pending[:written_size]

        del self.pending[:written_size]

        data_out_written.value = written_size

        if self.pending:
            return cef.RESPONSE_FILTER_NEED_MORE_DATA

        return cef.RESPONSE_FILTER_DONE

    def Read(self, data_in: memoryview | None, data_in_size: int, data_in_read: ctypes.c_size_t) -> None:
        if not data_in:
            return

        data_in_read.value = data_in_size
        chunk = self.held + data_in

        self.held.clear()

        self.pending += self.Rewrite(chunk)

    def Rewrite(self, chunk: bytearray) -> bytearray:
        if self.inserted:
            return chunk

        marker_index = chunk.find(self.marker)

        if marker_index >= 0:
            chunk[marker_index:marker_index] = self.insert
            self.inserted = True

            return chunk

        match_length = PartialMatch(chunk, self.marker)

        if not match_length:
            return chunk

        # The marker may continue in the next chunk. The input doesn't say
        # when it ends, a document that ends this way loses these bytes.
        self.held = chunk[-match_length:]

        del chunk[-match_length:]

        return chunk
