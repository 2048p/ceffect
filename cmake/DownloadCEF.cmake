# Downloads and extracts a CEF binary distribution into <dir>, only once per
# version, and sets CEF_ROOT to it.
function(download_cef version platform dir)
    set(name "cef_binary_${version}_${platform}_minimal")
    set(root "${dir}/${name}")

    if(NOT IS_DIRECTORY "${root}")
        set(archive "${dir}/${name}.tar.bz2")
        string(REPLACE "+" "%2B" url "https://cef-builds.spotifycdn.com/${name}.tar.bz2")

        file(DOWNLOAD "${url}.sha1" "${archive}.sha1")
        file(STRINGS  "${archive}.sha1" sha1)
        file(DOWNLOAD "${url}" "${archive}" EXPECTED_HASH SHA1=${sha1} SHOW_PROGRESS)

        file(ARCHIVE_EXTRACT INPUT "${archive}" DESTINATION "${dir}")
        file(REMOVE "${archive}" "${archive}.sha1")
    endif()

    set(CEF_ROOT "${root}" PARENT_SCOPE)
endfunction()
