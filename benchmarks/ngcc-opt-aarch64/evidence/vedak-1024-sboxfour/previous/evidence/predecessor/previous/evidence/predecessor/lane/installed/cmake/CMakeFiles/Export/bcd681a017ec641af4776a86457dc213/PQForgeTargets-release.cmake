#----------------------------------------------------------------
# Generated CMake target import file for configuration "Release".
#----------------------------------------------------------------

# Commands may need to know the format version.
set(CMAKE_IMPORT_FILE_VERSION 1)

# Import target "PQForge::Crypto" for configuration "Release"
set_property(TARGET PQForge::Crypto APPEND PROPERTY IMPORTED_CONFIGURATIONS RELEASE)
set_target_properties(PQForge::Crypto PROPERTIES
  IMPORTED_LOCATION_RELEASE "${_IMPORT_PREFIX}/lib/libpqforge.0.2.0.dylib"
  IMPORTED_SONAME_RELEASE "@rpath/libpqforge.0.dylib"
  )

list(APPEND _cmake_import_check_targets PQForge::Crypto )
list(APPEND _cmake_import_check_files_for_PQForge::Crypto "${_IMPORT_PREFIX}/lib/libpqforge.0.2.0.dylib" )

# Import target "PQForge::pqforge_cli" for configuration "Release"
set_property(TARGET PQForge::pqforge_cli APPEND PROPERTY IMPORTED_CONFIGURATIONS RELEASE)
set_target_properties(PQForge::pqforge_cli PROPERTIES
  IMPORTED_LOCATION_RELEASE "${_IMPORT_PREFIX}/bin/pqforge"
  )

list(APPEND _cmake_import_check_targets PQForge::pqforge_cli )
list(APPEND _cmake_import_check_files_for_PQForge::pqforge_cli "${_IMPORT_PREFIX}/bin/pqforge" )

# Commands beyond this point should not need to know the version.
set(CMAKE_IMPORT_FILE_VERSION)
