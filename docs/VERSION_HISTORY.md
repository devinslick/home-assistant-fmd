## Version History

### v1.1.4 - November 22, 2025 (Dependency Bump)
Maintenance release focusing on dependency updates and compatibility testing.

Changes:
- 📦 **Dependency**: Bumped `fmd-api` to `2.0.7`.
- ✅ Verified compatibility of the integration and full test suite with `fmd-api==2.0.7`.

### v1.1.3 - November 19, 2025 (Code Quality & Fixes)
Release focused on fixing polling interval persistence and improving code quality.

Changes:
- 🐛 **Fix**: Configured polling intervals now correctly persist across restarts (previously reverted to defaults).
- 🧹 **Strict Typing**: Comprehensive type hinting added to `device_tracker.py` for better code stability.
- 🛡️ **Robust Configuration**: Enhanced type safety when reading configuration values during startup.

### v1.1.2 - November 18, 2025 (Maintenance)
Maintenance release to update dependencies and improve polling reliability.

Changes:
- 🎯 **Smarter High Frequency Tracking**: High Frequency Mode now respects your "Location Source" selection (e.g., Cell Only, GPS Only) instead of always forcing "All Providers".
- 📦 **Updated dependency** to `fmd-api==2.0.5`
- 🛡️ **Polling reliability**: Added protection against overlapping updates to prevent task pile-ups and ensure schedule adherence.
- 🔄 **Improved polling logic**: Ensures polling tasks are managed correctly, preventing stalls if the server or device is slow to respond.

> Note: This release included efforts to address polling interval persistence; however, some restart-edge cases remained and were fully resolved in v1.1.3.

### v1.1.1 - November 11, 2025 (Hotfix)
Short maintenance release focused on restoring button functionality introduced with the fmd_api 2.0.4 upgrade.

Changes:
- Fix: Button entities (Lock device, Photo: Download, Wipe: Execute) now work reliably by constructing `Device(client, device_id)` instead of calling a non-existent `client.device()` method. This also restores lock functionality, including support for custom lock-screen messages.
- Tests/Docs: Updated Device class mocking in tests and added Windows test setup guide at `docs/TESTS_WINDOWS.md`.

### v1.1.0 - November 9, 2025 (fmd_api 2.0.4 Integration)
**🔐 Security & Feature Update**

This version adopts all improvements from fmd_api 2.0.4, with focus on security and safety features.

**Highlights:**
- 🔐 **Password-free authentication** - Credentials stored as secure artifacts (no raw passwords)
- 📸 **Modern picture API** - Updated to use `get_picture_blobs()` and `decode_picture()`
- 🔑 **Wipe PIN validation** - Added required PIN entity for device wipe safety
- 💬 **Lock message support** - Optional message parameter for lock screen display
- 🛡️ **Enhanced error handling** - Specific exception types with clear user messages
- 📦 **Updated dependency** to `fmd-api==2.0.4`

**New Entities:**
- `text.fmd_{device}_wipe_pin` - Required alphanumeric PIN for device wipe (password-mode)
- `text.fmd_{device}_lock_message` - Optional message to display on lock screen

**Security Improvements:**
- **No raw password storage**: Automatic migration to secure authentication artifacts
- **PIN validation**: Wipe command requires validated alphanumeric PIN (no spaces)
- **Better errors**: FmdAuthError, FmdConnectionError, FmdError with actionable messages

**API Changes:**
- Deprecated picture methods replaced with modern alternatives
- Lock command now supports optional message parameter (client sanitizes automatically)
- Wipe command requires PIN and always passes confirm=True flag

**Migration:**
- **Automatic** - Existing installations migrate to password-free auth on startup
- **Seamless** - No user action required for authentication upgrade
- **Required** - Must set wipe PIN before device wipe button will work
- **Optional** - Lock message is optional (lock works without it)

**Upgrade Notes:**
1. Update via HACS (or pull latest release) and restart Home Assistant
2. Authentication automatically migrates to secure artifacts (password removed)
3. **Action required**: Set "Wipe: PIN" text entity before attempting device wipe
4. Optional: Set "Lock: Message" text entity for lock screen messages

**Breaking Changes:**
- Device wipe now requires PIN to be set (safety improvement)
- Internal picture API methods replaced (user-facing behavior unchanged)

### v1.0.0 - November 6, 2025 (Stable Release)
**🎉 First Stable Release**

This version marks the transition from beta to a stable, production-ready integration.

**Highlights:**
- 📦 Updated core dependency to `fmd-api==2.0.3` (performance & robustness improvements)
- ✅ Declared stable: no known critical issues after extended beta test of 0.9.x line
- 🧪 Maintains high test coverage (≥96%) across all entity platforms
- 🔐 Improved photo/media handling reliability in varied Home Assistant environments
- 🛠 Refined internal executor usage for non-blocking decrypt and file operations

**Upgrade Notes:**
1. Update via HACS (or pull latest release) and restart Home Assistant.
2. No reconfiguration required; existing config entries migrate seamlessly.
3. If you were on a pre-0.9.0 version, review the 0.9.x notes below for feature additions.

**Post-Upgrade Validation Checklist (optional):**
- Confirm device tracker updates within your configured interval.
- Press Location Update button and verify fresh attributes (provider, timestamp).
- (Optional) Capture and Download a photo to confirm media folder access.

**Looking Ahead:**
- Focus will shift to stablity and minor improvements to work towards inclusion in Home Assistant Core.

**Thanks** to all testers who helped harden the 0.9.x series.

### v0.9.9 - November 4, 2025
**🚀 MAJOR REWRITE: fmd-api v2.0.1 Migration (Beta)**

This was the final beta milestone preceding the stable 1.0.0 release and represented the most significant architectural overhaul since project inception.

**Breaking Changes:**
- 🔧 **Complete API rewrite** - Migrated from `fmd-api v1.x` to `fmd-api v2.0.1`
  - All FMD server communication now uses the new `FmdClient` class
  - Improved async/await patterns throughout
  - Enhanced error handling and connection management
- 📦 **Updated dependencies** - Now requires `fmd-api==2.0.1`
- 🔄 **Config flow improvements** - Added reauthentication flow support
- ⚙️ **State persistence** - All configuration entities (numbers, switches, selects) now properly restore state across restarts
- 🧪 **Test infrastructure overhaul** - Full test suite rewritten for new API patterns

**New Features:**
- ✅ **Reauthentication flow** - Update credentials without removing/re-adding integration
- ✅ **Persistent settings** - Entity configurations survive Home Assistant restarts
- ✅ **Improved location updates** - High-frequency mode now more reliable with better request handling
- ✅ **Better error handling** - ConfigEntryNotReady for graceful service outage handling

**Under the Hood:**
- 🏗️ **Modern API patterns** - `FmdClient.create()` factory method for async initialization
- 🔐 **Enhanced security** - Improved encryption and decryption handling via executor
- 📊 **Type safety** - Comprehensive type hints with TYPE_CHECKING guards
- 🧪 **Test coverage** - Maintained ~94% coverage with all 193 tests passing
- 🔧 **CI/CD improvements** - Resolved dependency conflicts (josepy/acme, aiohttp)
- 📝 **Code quality** - Removed migration comments, unified type hints, strict imports

**Migration Guide:**
1. Backup your configuration (Settings → System → Backups)
2. Update the integration via HACS
3. Restart Home Assistant
4. Verify all entities are working correctly
5. If you experience authentication errors, use the new reauthentication flow:
   - Go to Settings → Devices & Services → FMD
   - Click the three dots → Reconfigure
   - Enter your credentials again

**Known Issues:**
- None currently - please report any issues on GitHub!

**Transition:** Community testing of this version informed the stability designation in v1.0.0.

**Technical Details:**
- All code strictly imports `FmdClient` (no fallback imports)
- Tests updated to mock `FmdClient` instead of legacy `FmdApi`
- Photo downloads use executor for decryption (non-blocking)
- Location polling respects configured intervals and sources
- Total entities: **20 per device**

**Credits:**
- Huge thanks to the FMD-FOSS team for the excellent FMD ecosystem
- Special thanks to beta testers and contributors

### v0.9.8 - October 26, 2025
**Test entity state restore**
- ✅ Extended solution for entity state to all that store values needing restored!
- Total entities: **20 per device**

### v0.9.7 - October 26, 2025
**Test entity state restore**
- ✅ Tested solution for entity state restore on restart/reload (Issue #1)
- Total entities: **20 per device**

### v0.9.6 - October 25, 2025
**Translations and code coverage**
- ✅ Added translation files for several languages
- ✅ Improved code testing coverage
- ✅ Initial work on reauthentication flow
- Total entities: **20 per device**

### v0.9.5 - October 24, 2025
**Graceful Error Handling & Linting**
- ✅ Added ConfigEntryNotReady exception for graceful handling of temporary service outages
- ✅ Fixed pre-commit pipeline with dynamic Python version support
- ✅ Resolved all linting issues (unused imports, line length violations)
- ✅ Improved code quality and compliance
- Total entities: **20 per device**

### v0.9.0 - October 22, 2025
**Major Refactor: PyPI Package Migration**
- ✅ Migrated from embedded `fmd_client` to PyPI package `fmd-api`
- ✅ Simplified dependencies and improved maintainability
- ✅ Separate versioning for API client library
- ✅ Photo storage management improvements
  - Changed photo count sensor to show total stored photos
  - Added `last_download_count` attribute
  - Renamed "Max photos to download" → "Photo: Max to retain"
  - Added "Photo: Auto-cleanup" switch (default OFF)
  - Automatic deletion of oldest photos when limit exceeded
- ✅ Fixed entity icons for location update and high-frequency interval
- ✅ **Official branding merged to Home Assistant brands repository**
  - Integration now displays official FMD icon globally
  - Available at: `custom_integrations/fmd/`
- Total entities: **20 per device**

### v0.8.3 - October 22, 2025
**Icon Improvements**
- ✅ Submitted integration branding to Home Assistant brands repository
- ✅ Improved entity icon definitions
- Total entities: 20 per device

### v0.8.2 - October 20, 2025
**Unit Conversion Feature**
- ✅ Added imperial units configuration option
- ✅ Converts speed (m/s → mph), altitude (m → ft), and GPS accuracy (m → ft)
- ✅ Added unit indicators in device tracker attributes
- ✅ Configurable during initial setup
- Total entities: 20 per device

### v0.8.1 - October 20, 2025
**UX Improvements: Entity Naming & Organization**
- ✅ Improved entity naming for better organization
- ✅ Photo entities grouped with "Photo:" prefix
- ✅ Wipe entities clearly marked with ⚠️ warning symbol
- ✅ Simplified select entity names
- Total entities: 19 per device

### v0.8.0 - October 20, 2025
**Phase 4: Device Wipe with Safety Mechanism**
- ✅ Added Device Wipe button (factory reset)
- ✅ Added Device Wipe Safety switch (60-second timeout)
- ✅ Enhanced logging for wipe operations
- ✅ Two-step safety process to prevent accidents
- ✅ MIT License added
- ✅ Comprehensive FMD team attribution
- Total entities: 19 per device

### v0.7.0 - October 20, 2025
**Phase 2: Configurable Location Source**
- ✅ Added Location Source select entity
- ✅ Four location modes: All/GPS/Cell/Last Known
- ✅ Battery-conscious tracking support
- Total entities: 17 per device

### v0.6.0 - October 2025
**Phase 1: Device Control Commands**
- ✅ Added Bluetooth, DND, and Ringer Mode control
- ✅ Select entity placeholder pattern
- Total entities: 16 per device

### v0.5.0 - October 2025
**Photo Capture & Download**
- ✅ Front & rear camera capture
- ✅ Photo download with encryption
- ✅ Media browser integration
- ✅ EXIF timestamp extraction

---

Release notes from v1.1.5 onward live on the GitHub [Releases](https://github.com/devinslick/home-assistant-fmd/releases) page.
