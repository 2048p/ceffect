# Downloads and extracts a CEF "minimal" binary distribution into
# third_party/cef/ (once per version and platform), then returns its root.

function(cef_download version out_root)
    if(CMAKE_SYSTEM_PROCESSOR MATCHES "ARM64|aarch64")
        set(platform "windowsarm64")
    elseif(CMAKE_SIZEOF_VOID_P EQUAL 8)
        set(platform "windows64")
    else()
        set(platform "windows32")
    endif()

    set(name "cef_binary_${version}_${platform}_minimal")
    set(dir  "${PROJECT_SOURCE_DIR}/third_party/cef")
    set(root "${dir}/${name}")

    if(NOT EXISTS "${root}/cmake/FindCEF.cmake")
        set(archive "${dir}/${name}.tar.bz2")
        string(REPLACE "+" "%2B" url "https://cef-builds.spotifycdn.com/${name}.tar.bz2")

        message(STATUS "Downloading ${name}")
        file(DOWNLOAD "${url}.sha1" "${archive}.sha1" STATUS status)
        list(GET status 0 code)
        if(NOT code EQUAL 0)
            message(FATAL_ERROR "Could not download ${url}.sha1: ${status}")
        endif()
        file(READ "${archive}.sha1" sha1)
        string(STRIP "${sha1}" sha1)

        file(DOWNLOAD "${url}" "${archive}" EXPECTED_HASH SHA1=${sha1} SHOW_PROGRESS)
        file(ARCHIVE_EXTRACT INPUT "${archive}" DESTINATION "${dir}")
        file(REMOVE "${archive}" "${archive}.sha1")
    endif()

    set(${out_root} "${root}" PARENT_SCOPE)
endfunction()
