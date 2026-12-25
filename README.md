# Home Assistant FMD Integration

[![hacs_badge](https://img.shields.io/badge/HACS-Default-orange.svg)](https://github.com/hacs/integration)
[![Tests](https://github.com/devinslick/home-assistant-fmd/actions/workflows/tests.yml/badge.svg?branch=main)](https://github.com/devinslick/home-assistant-fmd/actions/workflows/tests.yml)
[![codecov](https://codecov.io/gh/devinslick/home-assistant-fmd/branch/main/graph/badge.svg?token=W04KEUVQ8W)](https://codecov.io/gh/devinslick/home-assistant-fmd)
[![PyPI - Downloads](https://img.shields.io/pypi/dm/fmd-api)](https://pypi.org/project/fmd-api/)
[![GitHub release](https://img.shields.io/github/release/devinslick/home-assistant-fmd.svg)](https://github.com/devinslick/home-assistant-fmd/releases)

A Home Assistant custom integration for [FMD (Find My Device)](https://fmd-foss.org) that allows you to track and control Android devices running the FMD app through your self-hosted FMD server.

## About FMD

**FMD (Find My Device)** is a free and open source device tracking solution created by [Nulide](http://nulide.de) and maintained by the FMD-FOSS team.

- **FMD Android App**: https://gitlab.com/fmd-foss/fmd-android
- **FMD Server**: https://gitlab.com/fmd-foss/fmd-server
- **Website**: https://fmd-foss.org

This integration acts as a full **client** for your FMD server, providing seamless integration with Home Assistant. See [CREDITS.md](CREDITS.md) for full attribution.
It uses  [fmd_api](https://github.com/devinslick/fmd_api), which was written purpose-built for this integration to be able to interact with the FMD server.

## Table of Contents

1. [About FMD](#about-fmd)
2. [Quick Start Overview](#quick-start-overview)
3. [Prerequisites](#prerequisites)
4. [Installation](#installation)
5. [Configuration](#configuration)
6. [Entities Created](#entities-created)
7. [Features Implemented](#features-implemented)
8. [Performance and Resource Usage](#performance-and-resource-usage)
9. [Photo Workflow](#photo-workflow)
10. [Device Control](#device-control)
11. [Automation Examples](#automation-examples)
12. [Security and Privacy](#security-and-privacy)
13. [Testing](#testing)
14. [Roadmap](#roadmap)
15. [Troubleshooting](#troubleshooting)
16. [Frequently Asked Questions (FAQ)](#frequently-asked-questions-faq)
17. [Credits and Attribution](#credits-and-attribution)
18. [Contributions](#contributions)
19. [License](#license)

## Quick Start Overview

This integration provides **22 entities** to control your Android device:

🗺️ **Location Tracking**
- Real-time device location on Home Assistant map
- Multiple location providers (GPS, network, fused, cell)
- Configurable accuracy filtering
- On-demand location updates

📱 **Remote Commands**
- Ring device at max volume
- Lock device remotely
- Toggle Bluetooth on/off
- Control Do Not Disturb mode
- Change ringer mode (Normal/Vibrate/Silent)
- Factory reset with safety protection

📸 **Photo Capture**
- Remote camera control (front & rear)
- Automatic photo download to media library
- EXIF timestamp extraction
- Media browser integration

⚙️ **Smart Tracking**
- Normal polling mode (configurable interval)
- High-frequency active tracking mode
- Battery-conscious location source selection
- GPS only, Cell only, or Last Known options

## Screenshots

| FMD device page | Configuration flow |
|---|---|
| ![FMD device page in Home Assistant](docs/images/device-page.png) | ![FMD configuration flow](docs/images/config-flow.png) |

Captured from a Home Assistant 2026.11 dev instance against a mock FMD server — demo data only, no real devices or locations.

## Prerequisites

Before installing this integration, you need:

### Required:
1. ✅ **Home Assistant** 2024.1 or newer (the minimum enforced at install time)
2. ✅ **FMD Server** (self-hosted or the official hosted instance)
   - Self-hosted or hosted instance
   - HTTPS strongly recommended for security; plain HTTP also works for the API (via fmd-api 2.0.9+), but the FMD server's own web interface requires TLS
   - FMD server must be accessible from Home Assistant
   - **Compatibility**: the integration speaks both FMD protocols and negotiates per account:

| Integration | Bundled client | FMD Server | Notes |
|---|---|---|---|
| 1.2.0 and newer | fmd-api 3.x | v1 (≤ 0.16.x) and v2 (≥ 0.17.0) | Protocol detected automatically per account |
| 1.1.x and older | fmd-api 2.x | v1 only | Setup fails with a 403 against accounts migrated to protocol v2 |

   - FMD Server is pre-1.0 upstream: pin a version and read the server changelog before upgrading (see the [upstream installation guide](https://fmd-foss.org/docs/fmd-server/installation/overview)).
3. ✅ **Android Device** with FMD app installed
   - Android 7.0 or newer
   - FMD app from [F-Droid](https://f-droid.org/packages/de.nulide.findmydevice/) or [GitLab](https://gitlab.com/fmd-foss/fmd-android)
   - Android device connect to a [self-hosted](https://fmd-foss.org/docs/fmd-server/overview) or [hosted](https://server.fmd-foss.org/) FMD server
4. ✅ **FMD Account Credentials**
   - Device ID (from FMD app settings)
   - Password (set when registering device)

### Optional (for specific features):
- **Bluetooth Control**: Android 12+ with BLUETOOTH_CONNECT permission
- **DND/Ringer Control**: Do Not Disturb Access permission granted to FMD app
- **Device Wipe**: Device Admin permission granted to FMD app
- **Photos**: Camera permissions granted to FMD app

### Not Required:
- ❌ User access to the FMD server - this integration connects directly to the FMD API
- ❌ Public IP address (works on your local network if you are self-hosting FMD)
- ❌ Cloud services (fully self-hosted)

## Installation

<!-- ha-marketplace:exclude-start -->

### One-click install (My link)

[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=devinslick&repository=home-assistant-fmd&category=integration)

### HACS Installation (Recommended)

Install from the Marketplace (built into Home Assistant since 2026.11) or via HACS on older versions — FMD ships in the default catalog. A custom-repository install also works today.

#### HACS (Default Store)
1. Open HACS in Home Assistant
2. Click the + button and search for "FMD"
3. Click "Download" and restart Home Assistant

#### HACS (Custom Repository)
1. Open HACS in Home Assistant
2. Click the three dots in the top right corner and select **Custom repositories**
3. Add this repository URL: `https://github.com/devinslick/home-assistant-fmd`
4. Select **Integration** as the category
5. Click **Add**
6. Click the "+" button in HACS
7. Search for "FMD" or "Find My Device"
8. Click "Download"
9. Restart Home Assistant

### Manual Installation

1.  Copy the `custom_components/fmd` directory to your Home Assistant `custom_components` directory.
2.  Restart Home Assistant.

<!-- ha-marketplace:exclude-end -->

## Configuration

1.  Go to **Settings** -> **Devices & Services**.
2.  Click **Add Integration**.
3.  Search for "FMD" and select it.
4.  Enter your FMD server URL, ID, and password.
5.  Configure the polling interval (in minutes) and location accuracy filtering.
    - **Allow inaccurate locations** (default: disabled) - When unchecked, filters out low-accuracy location updates from providers like BeaconDB. By default only Fused, GPS, and network locations will be accepted.
    - **Use imperial units** (default: disabled) - When checked, converts metric measurements to imperial (meters → feet, m/s → mph)
6.  Click **Submit**.

## Entities Created

The integration will create the following entities for each configured FMD device:

### Device Tracker
- **Device Tracker** - Displays the current location of your device on the map
  - Entity ID example: `device_tracker.fmd_test_user`
  - Updates automatically based on the configured polling interval
  - Shows latitude, longitude, and other location metadata
  - **Attributes:**
    - `battery_level` - Device battery percentage (0-100)
    - `provider` - Location provider used by the device (e.g., `fused`, `gps`, `network`, `BeaconDB`)
    - `last_poll_time` - ISO timestamp when Home Assistant last polled the FMD server
    - `device_timestamp` - Human-readable timestamp when the device sent the location to FMD server
    - `device_timestamp_ms` - Unix timestamp (milliseconds) when the device sent the location to FMD server
    - `gps_accuracy` - GPS accuracy in meters (or feet if imperial units enabled)
    - `gps_accuracy_unit` - Unit of measurement for GPS accuracy ("m" or "ft")
    - `altitude` - Altitude in meters (or feet if imperial units enabled)
    - `altitude_unit` - Unit of measurement for altitude ("m" or "ft")
    - `speed` - Speed in meters per second (or mph if imperial units enabled)
    - `speed_unit` - Unit of measurement for speed ("m/s" or "mph")
    - `heading` - Direction/bearing in degrees 0-360° (optional - only present when device is moving)

### Number Entities (Configuration)
- **Update Interval** - Set the standard polling interval (1-1440 minutes, default: 30)
  - Entity ID example: `number.fmd_test_user_update_interval`
  - Controls how frequently the integration checks for location updates in normal mode
  - ✅ **Changes take effect immediately** - No reload required!

- **High Frequency Interval** - Set the high-frequency polling interval (1-60 minutes, default: 5)
  - Entity ID example: `number.fmd_test_user_high_frequency_interval`
  - Controls the polling rate when High Frequency Mode is enabled
  - ✅ **Changes take effect immediately** - If high-frequency mode is active, the new interval is applied right away

- **Photo: Max to retain** - Set maximum photos to keep in media folder (1-50, default: 10)
  - Entity ID example: `number.fmd_test_user_max_photos`
  - Controls retention limit for automatic cleanup
  - When "Photo: Auto-cleanup" is enabled, oldest photos are deleted after download if total exceeds this limit
  - Also controls how many photos are fetched from server (downloads N most recent)

### Button Entities (Configuration)
- **Location Update** - Request a new location from the device
  - Entity ID example: `button.fmd_test_user_location_update`
  - Sends a command to the FMD device to capture a new location using all available providers (Fused, GPS, network, cell)
  - Waits 10 seconds for the device to respond, then fetches the updated location from the server

- **Volume: Ring device** - Make the device ring at maximum volume
  - Entity ID example: `button.fmd_test_user_ring`
  - Sends a ring command to the device, making it play a loud sound
  - Useful for finding a lost device nearby

- **Lock device** - Lock the device screen
  - Entity ID example: `button.fmd_test_user_lock`
  - Sends a lock command to secure the device
  - **Optional message support**: Set "Lock: Message" text entity to display a message on the lock screen
  - Example use: "Lost phone - please call 555-1234" or contact information
  - Client automatically sanitizes message for safety
  - Useful if device is lost or stolen

- **Photo: Capture front** - Take a photo with the front-facing camera
  - Entity ID example: `button.fmd_test_user_capture_front`
  - Sends a "camera front" command to the device
  - Device captures photo and uploads to FMD server (~15-30 seconds)
  - Press "Photo: Download" button afterwards to retrieve the photo

- **Photo: Capture rear** - Take a photo with the rear-facing camera
  - Entity ID example: `button.fmd_test_user_capture_rear`
  - Sends a "camera back" command to the device
  - Device captures photo and uploads to FMD server (~15-30 seconds)
  - Press "Photo: Download" button afterwards to retrieve the photo

- **Photo: Download** - Download photos from server to media folder
  - Entity ID example: `button.fmd_test_user_download_photos`
  - Fetches the N most recent photos from server (N = "Max Photos to Download" setting)
  - Decrypts and saves photos to `/config/media/fmd/device_name` folder
  - Photos automatically appear in Home Assistant's Media Browser
  - Updates the "Photo Count" sensor

- **Wipe: ⚠️ Execute ⚠️** - ⚠️ **DANGEROUS**: Factory reset the device (erases ALL data)
  - Entity ID example: `button.fmd_test_user_wipe_device`
  - **Requirements:**
    1. "Wipe: ⚠️ Safety switch ⚠️" must be enabled first
    2. "Wipe: PIN" must be set with a valid alphanumeric PIN
  - Validates PIN before sending wipe command (alphanumeric ASCII, no spaces)
  - Always passes confirmation flag to prevent accidental execution
  - ⚠️ **THIS CANNOT BE UNDONE** - All data on device will be permanently erased
  - Safety switch automatically disables after use to prevent accidental repeated presses
  - Icon: `mdi:delete-forever` to indicate destructive action

### Switch Entities (Configuration)
- **High Frequency Mode** - Enable active tracking with device location requests
  - Entity ID example: `switch.fmd_test_user_high_frequency_mode`
  - When enabled:
    - Immediately requests a new location from the device
    - Switches to high-frequency polling interval
    - Each poll requests fresh location data from the device using the selected **Location Source**
  - When disabled, returns to normal polling interval
  - ⚠️ **Battery impact**: Active tracking drains device battery faster
  - Useful for tracking during active travel, emergencies, or finding lost devices

- **Location: allow inaccurate updates** - Toggle location filtering
  - Entity ID example: `switch.fmd_test_user_allow_inaccurate`
  - When **off** (default): Blocks location updates from low-accuracy providers (e.g., BeaconDB). Only accepts updates from accurate providers (Fused, GPS, and network).
  - When **on**: Accepts all location updates regardless of provider accuracy.
  - _Note: You can also configure this during initial setup via the config flow._

- **Photo: Auto-cleanup** - Automatic deletion of old photos
  - Entity ID example: `switch.fmd_test_user_photo_auto_cleanup`
  - When **on**: Automatically deletes oldest photos after download if total exceeds "Photo: Max to retain" limit
  - When **off** (default): Photos are never automatically deleted
  - Deletion is based on file modification time (oldest first)
  - ⚠️ **Warning**: Deleted photos cannot be recovered

- **Wipe: ⚠️ Safety switch ⚠️** - Safety switch for device wipe command
  - Entity ID example: `switch.fmd_test_user_device_wipe_safety`
  - Must be enabled before the "Wipe: ⚠️ Execute ⚠️" button will function
  - ⚠️ **Automatically disables after 60 seconds** for safety
  - ⚠️ **DANGEROUS**: Only enable if you intend to wipe the device
  - Icon: `mdi:alert-octagon` to indicate danger

### Select Entities (Configuration)
- **Location Source** - Choose which location provider the Location Update button uses
  - Entity ID example: `select.fmd_test_user_location_source`
  - Options: "All Providers (Default)", "GPS Only (Accurate)", "Cell Only (Fast)", "Last Known (No Request)"
  - **All Providers**: Uses GPS, network, and fused location (most reliable)
  - **GPS Only**: Best accuracy but slower, requires clear sky view
  - **Cell Only**: Fast but less accurate, uses cellular towers
  - **Last Known**: Returns cached location without new GPS request (instant, no battery use)
  - Selection persists and is used by the Location Update button

- **Bluetooth** - Send Bluetooth enable/disable commands
  - Entity ID example: `select.fmd_test_user_bluetooth_command`
  - Options: "Send Command...", "Enable Bluetooth", "Disable Bluetooth"
  - Sends command to device, then resets to "Send Command..." placeholder
  - ⚠️ **Requires Android 12+ BLUETOOTH_CONNECT permission**

- **Volume: Do Not Disturb** - Send DND enable/disable commands
  - Entity ID example: `select.fmd_test_user_do_not_disturb_command`
  - Options: "Send Command...", "Enable Do Not Disturb", "Disable Do Not Disturb"
  - Sends command to device, then resets to placeholder
  - ⚠️ **Requires Do Not Disturb Access permission**

- **Volume: Ringer mode** - Set device ringer mode
  - Entity ID example: `select.fmd_test_user_ringer_mode_command`
  - Options: "Send Command...", "Normal (Sound + Vibrate)", "Vibrate Only", "Silent"
  - Sends command to device, then resets to placeholder
  - ⚠️ **Requires Do Not Disturb Access permission**
  - ⚠️ **Note**: Silent mode also enables Do Not Disturb (Android behavior)

### Text Entities (Configuration)
- **Wipe: PIN** - Alphanumeric PIN required for device wipe command
  - Entity ID example: `text.fmd_test_user_wipe_pin`
  - **Required for wipe operation** - Must be set before "Wipe: ⚠️ Execute ⚠️" button will work
  - **Validation requirements:**
    - Must be alphanumeric (letters and numbers only)
    - Cannot contain spaces
    - Must contain only ASCII characters
  - Password-mode text input (masked in UI for security)
  - ⚠️ **Note**: Current FMD server versions require 8+ character PINs for new accounts
  - Stored securely in config entry
  - Icon: `mdi:key-variant`

- **Lock: Message** - Optional message to display on locked device screen
  - Entity ID example: `text.fmd_test_user_lock_message`
  - **Optional** - If set, message will be shown when device is locked
  - Plain text input (max 500 characters)
  - Client automatically sanitizes dangerous characters for safety
  - Useful for contact information or instructions (e.g., "Lost phone - call 555-1234")
  - Icon: `mdi:message-text-lock`

### Sensor Entities
- **Photo count** - Total number of photos stored in media folder
  - Entity ID example: `sensor.fmd_test_user_photo_count`
  - Shows total `.jpg` files currently in `/config/media/fmd/`
  - **Attributes:**
    - `last_download_count` - Number of photos downloaded in the last operation
    - `last_download_time` - ISO timestamp of the last photo download
    - `photos_in_media_folder` - Same as main value (kept for backward compatibility)

**All entities are grouped together under a single FMD device** in Home Assistant (e.g., "FMD test-user").

### Example Entity IDs
For a user with FMD account ID `test-user`, the following entities will be created:

**Device Tracker:**
1. `device_tracker.fmd_test_user` - Device location tracker

**Number Entities (3):**
2. `number.fmd_test_user_update_interval` - Standard polling interval setting
3. `number.fmd_test_user_high_frequency_interval` - High-frequency polling interval setting
4. `number.fmd_test_user_max_photos` - Max photos to download setting

**Button Entities (7):**
5. `button.fmd_test_user_location_update` - Location update trigger
6. `button.fmd_test_user_ring` - Ring device trigger
7. `button.fmd_test_user_lock` - Lock device trigger
8. `button.fmd_test_user_capture_front` - Capture front camera photo
9. `button.fmd_test_user_capture_rear` - Capture rear camera photo
10. `button.fmd_test_user_download_photos` - Download photos from server
11. `button.fmd_test_user_wipe_device` - ⚠️ Device wipe (factory reset)

**Switch Entities (4):**
12. `switch.fmd_test_user_high_frequency_mode` - High-frequency mode toggle
13. `switch.fmd_test_user_allow_inaccurate` - Location accuracy filter toggle
14. `switch.fmd_test_user_photo_auto_cleanup` - Photo: Auto-cleanup toggle
15. `switch.fmd_test_user_device_wipe_safety` - Safety switch for device wipe

**Select Entities (4):**
16. `select.fmd_test_user_location_source` - Location provider selection
17. `select.fmd_test_user_bluetooth_command` - Bluetooth enable/disable commands
18. `select.fmd_test_user_do_not_disturb_command` - DND enable/disable commands
19. `select.fmd_test_user_ringer_mode_command` - Ringer mode commands

**Text Entities (2):**
20. `text.fmd_test_user_wipe_pin` - Wipe PIN (required for device wipe)
21. `text.fmd_test_user_lock_message` - Lock message (optional for lock command)

**Sensor Entities (1):**
22. `sensor.fmd_test_user_photo_count` - Total stored photos on server

**Total: 22 entities per device**

_Note: Hyphens in your FMD account ID will be converted to underscores in entity IDs._

## Features Implemented
- **Dynamic polling interval updates** - Changes take effect immediately without restart
- **High-frequency active-tracking mode** - Requests fresh device location at faster intervals (battery intensive)
- **Location update button** - Triggers immediate on-demand location update from device
- **Configurable location source** - Choose between All Providers, GPS Only, Cell Only, or Last Known location
- **Location accuracy filtering** - Filters inaccurate providers (BeaconDB) while accepting accurate ones (Fused, GPS, network)
- **Location metadata attributes** - Tracks GPS accuracy, altitude, speed, and heading
- **Ring button** - Makes device play loud sound at maximum volume
- **Lock button** - Remotely locks the device screen
- **Multiple location provider support** - Fused (Android's best), GPS, network, and cell tower
- **Smart location selection** - Checks up to 5 recent locations to find most recent accurate one
- **Photo capture** - Remote front and rear camera photo capture
- **Photo download** - Download and decrypt photos from FMD server
- **Media browser integration** - Photos automatically appear in Home Assistant's media browser
- **Configurable photo downloads** - Set how many recent photos to download (1-50)
- **EXIF timestamp extraction** - Photos named with capture date/time for chronological sorting
- **Bluetooth control** - Send enable/disable Bluetooth commands to device
- **Do Not Disturb control** - Send enable/disable DND commands to device
- **Ringer mode control** - Set device ringer to Normal, Vibrate, or Silent mode
- **Device wipe** - Factory reset device with safety switch protection (60-second timeout)

## Performance and Resource Usage

### Polling Intervals

**Normal Mode** (default: 15 minutes)
- Minimal battery drain on device
- Queries FMD server for existing location data
- Does NOT request new device location from the android device
- Recommended for stationary devices and those that are sensitive to battery drain

**High Frequency Mode** (default: 5 minutes)
- ⚠️ **Higher battery drain** - requests new location each poll
- Actively asks device for new location information from a configured source
- Best for: lost device tracking, active travel while charging
- Auto-disable after tracking session

### Battery Impact on Android Device

| Feature | Battery Impact | When to Use |
|---------|----------------|-------------|
| Normal polling | ⚡ Minimal | Always |
| High frequency mode | ⚡⚡⚡ High | Lost device, active tracking |
| GPS Only location | ⚡⚡⚡ High | Need accuracy |
| Cell Only location | ⚡ Minimal | Fast/rough location |
| Last Known location | ⚡ None | No new request needed |
| Photo capture | ⚡⚡ Medium | As needed |

### Home Assistant Resource Usage

**Storage:**
- Photos: ~2-3 MB per photo
- Default 10 photos = ~25 MB per device
- Max 50 photos = ~125 MB per device
- Location data: Negligible (<1 MB)

**Network:**
- Location poll: ~1-5 KB per request
- Photo download: ~2-3 MB per photo
- Encrypted data transfer (HTTPS recommended)

**CPU:**
- Decryption: Minimal (async operations)
- Photo processing: Medium (EXIF extraction)
- Normal operation: Low impact

### Optimization Tips

**For Battery Life:**
- Use "Cell Only (Fast)" when battery < 30%
- Use "GPS Only (Accurate)" when charging
- Increase normal polling interval (60+ minutes)
- Disable high frequency mode when not needed

**For Accuracy:**
- Location Source: "GPS Only (Accurate)"
- Allow Inaccurate Locations: OFF
- High Frequency Mode: ON (when tracking actively)

**For Storage:**
- Set Max Photos to 5-10 (not 50)
- Manually delete old photos periodically
- Consider automation to clean media folder

## Photo Workflow

The integration provides complete photo management functionality:

1. **Capture a Photo:**
   - Press "Capture Front Camera" or "Capture Rear Camera" button
   - Wait 15-30 seconds for device to capture and upload to server

2. **Download Photos:**
   - Set "Max Photos to Download" to desired number (default: 10)
   - Press "Download Photos" button
   - Photos are fetched, decrypted, and saved to `/config/media/fmd/<device-id>/` or `/media/fmd/<device-id>/`

3. **View Photos:**
   - Navigate to **Media** → **FMD** in Home Assistant
   - Click on your device folder (e.g., `test-user`)
   - Browse photos in grid view
   - Click to view full size
   - Use photos in automations or notifications

**Photo Storage:**
- Location: `/media/fmd/<device-id>/` (Docker/Core/K8s) or `/config/media/fmd/<device-id>/` (HAOS)
- Format: `photo_YYYYMMDD_HHMMSS_<hash>.jpg` (timestamp from EXIF data + content hash)
  - Example: `photo_20251019_150034_705a8c9f.jpg`
  - Timestamp extracted from EXIF `DateTimeOriginal` tag (when photo was captured)
  - Falls back to `photo_<hash>.jpg` if EXIF data is missing
- Size: ~2-3 MB per photo
- Organization: Each device has its own subdirectory
- Chronological sorting: Photos appear in capture order thanks to timestamp prefix
- Duplicate prevention: Content hash suffix prevents re-downloading identical photos
- No automatic polling - photos are downloaded only when requested

## Device Control
The integration provides remote control commands for your FMD device:

### Location Source Selection
Configure which location provider is used by the **Location Update button** AND **High Frequency Mode**:
- **All Providers (Default)**: Uses GPS, network, and fused location for best reliability
- **GPS Only (Accurate)**: Most accurate but slower, requires clear sky view, uses more battery
- **Cell Only (Fast)**: Fast but less accurate, uses cellular tower triangulation
- **Last Known (No Request)**: Returns cached location without new GPS request (instant, no battery use)

Use the Location Source select entity to change the provider. The setting persists and affects:
1. **Manual Updates**: When pressing the "Location Update" button.
2. **High Frequency Mode**: When active tracking is enabled, each poll uses this source.

*Note: Normal polling mode (passive) is unaffected by this setting as it only fetches existing data from the server.*

**Example automation for enabling battery-conscious location tracking:**
```yaml
automation:
  - alias: "FMD: Use GPS when charging, Cell when on battery"
    trigger:
      - platform: state
        entity_id: binary_sensor.my_phone_is_charging
    action:
      - service: select.select_option
        target:
          entity_id: select.fmd_test_user_location_source
        data:
          option: >
            {% if trigger.to_state.state == 'on' %}
              GPS Only (Accurate)
            {% else %}
              Cell Only (Fast)
            {% endif %}
      - service: switch.turn_on
        target:
          entity_id: switch.fmd_test_user_high_frequency_mode
```

### Bluetooth Control
Use the Bluetooth command select entity to enable or disable Bluetooth:
- Select "Enable Bluetooth" to turn on Bluetooth
- Select "Disable Bluetooth" to turn off Bluetooth
- Requires Android 12+ BLUETOOTH_CONNECT permission
- Entity resets to "Send Command..." after sending

### Do Not Disturb Control
Use the DND command select entity to control Do Not Disturb mode:
- Select "Enable Do Not Disturb" to enable DND
- Select "Disable Do Not Disturb" to disable DND
- Requires Do Not Disturb Access permission
- Useful for bedtime automations or meeting mode

### Ringer Mode Control
Use the Ringer Mode command select entity to change device ringer:
- Select "Normal (Sound + Vibrate)" for full sound
- Select "Vibrate Only" for vibrate-only mode
- Select "Silent" for silent mode (also enables DND)
- Requires Do Not Disturb Access permission

### Device Wipe (Factory Reset)
⚠️ **DANGEROUS COMMAND** - Permanently erases all data on the device!

To protect against accidental wipes, this feature requires a two-step process:

1. **Enable Safety Switch:**
   - Turn on the "Wipe: ⚠️ Safety switch ⚠️"
   - This allows the wipe button to function
   - ⏰ **Automatically disables after 60 seconds**

2. **Press Wipe Button:**
   - While safety switch is enabled, press "Wipe: ⚠️ Execute ⚠️" button
   - Device will be factory reset (all data erased)
   - Safety switch automatically disables after use

**Use Cases:**
- Device is lost/stolen and you want to protect your data
- Device needs to be decommissioned or sold
- Final resort for security/privacy protection

**Important Notes:**
- This command **CANNOT BE UNDONE**
- All data: apps, files, photos, accounts (EVERYTHING!) will be deleted
- Device will return to factory settings
- You'll need physical access to set up the device again

**Note:** Bluetooth, DND, and Ringer commands are fire-and-forget. Home Assistant doesn't track the actual device state, so the select entities always show "Send Command..." as a placeholder.

## Automation Examples

### Basic Location Tracking

**Notify when device arrives home:**
```yaml
automation:
  - alias: "FMD: Notify device arrived home"
    trigger:
      - platform: zone
        entity_id: device_tracker.fmd_my_phone
        zone: zone.home
        event: enter
    action:
      - service: notify.mobile_app
        data:
          title: "Device Tracking"
          message: "My phone arrived home"
```

**Track device leaving work:**
```yaml
automation:
  - alias: "FMD: Start tracking when leaving work"
    trigger:
      - platform: zone
        entity_id: device_tracker.fmd_my_phone
        zone: zone.work
        event: leave
    action:
      - service: switch.turn_on
        target:
          entity_id: switch.fmd_my_phone_high_frequency_mode
      - delay:
          minutes: 30
      - service: switch.turn_off
        target:
          entity_id: switch.fmd_my_phone_high_frequency_mode
```

### Remote Device Control

**Bedtime routine - Enable DND:**
```yaml
automation:
  - alias: "FMD: Bedtime DND"
    trigger:
      - platform: time
        at: "22:00:00"
    action:
      - service: select.select_option
        target:
          entity_id: select.fmd_my_phone_do_not_disturb_command
        data:
          option: "Enable Do Not Disturb"
```

**Morning routine - Disable DND:**
```yaml
automation:
  - alias: "FMD: Morning wake up"
    trigger:
      - platform: time
        at: "07:00:00"
    condition:
      - condition: state
        entity_id: binary_sensor.workday_sensor
        state: "on"
    action:
      - service: select.select_option
        target:
          entity_id: select.fmd_my_phone_do_not_disturb_command
        data:
          option: "Disable Do Not Disturb"
```

**Silent mode during meetings:**
```yaml
automation:
  - alias: "FMD: Silent during calendar events"
    trigger:
      - platform: state
        entity_id: calendar.work_calendar
        to: "on"
    action:
      - service: select.select_option
        target:
          entity_id: select.fmd_my_phone_ringer_mode_command
        data:
          option: "Silent"
```

### Lost Device Actions

**Ring when device battery is low and not home:**
```yaml
automation:
  - alias: "FMD: Low battery not home alert"
    trigger:
      - platform: numeric_state
        entity_id: device_tracker.fmd_my_phone
        attribute: battery_level
        below: 15
    condition:
      - condition: not
        conditions:
          - condition: zone
            entity_id: device_tracker.fmd_my_phone
            zone: zone.home
    action:
      - service: notify.mobile_app
        data:
          title: "Low Battery Warning"
          message: "Phone battery at {{ states.device_tracker.fmd_my_phone.attributes.battery_level }}% and not home!"
      - service: button.press
        target:
          entity_id: button.fmd_my_phone_location_update
```

**Auto-capture photo when device enters geofence:**
```yaml
automation:
  - alias: "FMD: Capture photo on suspicious movement"
    trigger:
      - platform: zone
        entity_id: device_tracker.fmd_my_phone
        zone: zone.suspicious_area
        event: enter
    action:
      - service: button.press
        target:
          entity_id: button.fmd_my_phone_capture_rear
      - delay:
          seconds: 30
      - service: button.press
        target:
          entity_id: button.fmd_my_phone_download_photos
      - service: notify.mobile_app
        data:
          title: "Security Alert"
          message: "Device entered restricted zone - photo captured"
```

**Auto-capture photo when someone interacts with it (prior to unlock)**
```yaml
automation:
  - alias: "FMD: Capture photo on device interaction (uses optional sensor from Home Assistant App)"
    trigger:
      - trigger: state
        entity_id: binary_sensor.mydevice_interactive
        from: "off"
        to: "on"
    action:
      - service: button.press
        target:
          entity_id: button.fmd_my_phone_capture_rear
```
### Smart Tracking Modes

**Adaptive location precision based on motion:**
```yaml
automation:
  - alias: "FMD: Adaptive location precision"
    trigger:
      - platform: state
        entity_id: device_tracker.fmd_my_phone
        attribute: speed
    action:
      - choose:
          # Moving fast (vehicle) - use GPS only
          - conditions:
              - condition: template
                value_template: "{{ state_attr('device_tracker.fmd_my_phone', 'speed') | float(0) > 5 }}"
            sequence:
              - service: select.select_option
                target:
                  entity_id: select.fmd_my_phone_location_source
                data:
                  option: "GPS Only (Accurate)"
          # Stationary - use last known (save battery)
          - conditions:
              - condition: template
                value_template: "{{ state_attr('device_tracker.fmd_my_phone', 'speed') | float(0) == 0 }}"
            sequence:
              - service: select.select_option
                target:
                  entity_id: select.fmd_my_phone_location_source
                data:
                  option: "Last Known (No Request)"
        # Default - use all providers
        default:
          - service: select.select_option
            target:
              entity_id: select.fmd_my_phone_location_source
            data:
              option: "All Providers (Default)"
```

### Photo Management

**Daily photo capture and download:**
```yaml
automation:
  - alias: "FMD: Daily surveillance photo"
    trigger:
      - platform: time
        at: "12:00:00"
    action:
      - service: button.press
        target:
          entity_id: button.fmd_my_phone_capture_front
      - delay:
          seconds: 30
      - service: button.press
        target:
          entity_id: button.fmd_my_phone_download_photos
```

**Notify when new photos downloaded:**
```yaml
automation:
  - alias: "FMD: Photo download notification"
    trigger:
      - platform: state
        entity_id: sensor.fmd_my_phone_photo_count
    condition:
      - condition: template
        value_template: "{{ trigger.to_state.state | int(0) > trigger.from_state.state | int(0) }}"
    action:
      - service: notify.mobile_app
        data:
          title: "FMD Photos"
          message: "Downloaded {{ trigger.to_state.state }} new photo(s) from device"
```

## Security and Privacy

### Password-Free Authentication (fmd_api 2.0.4+)

**🔐 Enhanced Security with Authentication Artifacts**

Starting with fmd_api 2.0.4, this integration uses **password-free authentication** for improved security:

- **No raw password storage**: Your FMD password is never stored in Home Assistant
- **Secure artifacts**: Uses authentication tokens, private keys, and password hash instead
- **Automatic migration**: Existing installations automatically upgrade to secure storage
- **Seamless reauth**: Client automatically refreshes tokens without re-entering password
- **Future-proof**: Designed for long-term secure authentication

**How It Works:**
1. During initial setup, you enter your FMD password once
2. Integration authenticates and immediately exports secure artifacts
3. Password is discarded - only artifacts are stored
4. On startup, integration uses artifacts to reconnect (no password needed)
5. If credentials expire, reauth flow generates new artifacts

**Migration for Existing Users:**
- Automatic on next restart after upgrade
- No action required - seamless transition
- Old password-based entries converted to artifacts
- Reauth flow also uses new artifact-based system

### Best Practices

**🔐 Secure Your FMD Server**
- Use HTTPS (not HTTP) for your FMD server URL
- Use strong, unique passwords (20+ characters recommended)
- Run FMD server on a private network or VPN
- Keep FMD server software updated
- Use firewall rules to restrict access

**🔑 Home Assistant Security**
- Enable authentication on Home Assistant
- Use strong passwords or API tokens
- Consider network isolation for device tracking
- Regularly review Home Assistant logs
- Keep Home Assistant updated

**📱 Android App Permissions**

The FMD Android app requires these permissions:
- ✅ Location (always) - For tracking
- ✅ Camera - For photo capture
- ✅ Device Admin - For lock/wipe commands
- ⚠️ Bluetooth (Android 12+) - For Bluetooth control
- ⚠️ Do Not Disturb Access - For DND/ringer commands

**Grant permissions cautiously** - only enable what you need.

**🚨 Device Wipe Protection**

The integration includes multiple safety layers:
1. **Wipe PIN required** - Must set alphanumeric PIN (no spaces) before wipe works
2. **Safety switch required** - Must enable before wipe button activates
3. **60-second timeout** - Safety auto-disables after 1 minute
4. **PIN validation** - Ensures proper format before sending command
5. **Extensive logging** - CRITICAL warnings in logs
6. **Auto-disable after use** - Prevents repeated presses
7. **Cannot be undone** - Final warning in documentation

**PIN Requirements (fmd_api 2.0.4+):**
- Must be alphanumeric (letters and numbers only)
- Cannot contain spaces or special characters
- Must be ASCII characters only
- Recommended: 8+ characters (future-proofing)
- Set via "Wipe: PIN" text entity before attempting wipe

**⚠️ Privacy Considerations**
- Location data is encrypted in transit (RSA + AES-GCM)
- Photos are encrypted on FMD server
- Data is decrypted only on Home Assistant
- Photos stored locally on Home Assistant
- Review Home Assistant's `media/fmd/` permissions
- Consider who has access to your Home Assistant instance

**💡 Recommendations**
- Use this integration only on devices you own
- Inform device users they are being tracked
- Comply with local laws regarding tracking/surveillance
- Use device wipe only as last resort
- Test features in safe environment first
- Keep backups of important device data

## Testing

The integration ships a comprehensive unit suite — config flow, all entity platforms, setup/unload and error paths — with coverage reported to Codecov. See [TESTING.md](TESTING.md) for how to run it locally and [`.github/workflows/tests.yml`](.github/workflows/tests.yml) for the CI definition.

## Roadmap

**Medium Priority:**
- **Device stats** - Display network information
  - IP address, WiFi SSID, WiFi BSSID
  - Requires FMD "stats" command parsing

- **GPS status** - Display GPS and battery status
  - GPS state (on/off), battery level
  - Requires FMD "gps" command parsing

**Low Priority:**
- **Account deletion** - FMD account management
  - Requires FMD server API addition

Note: Home Assistant no longer accepts new integrations into Core ([policy, 2026-12-01](https://contributors.home-assistant.io/blog/2026/12/01/new-integrations-go-to-the-marketplace/)) — this integration ships through the Marketplace/HACS.

## Troubleshooting

### Location not updating
- Check that your FMD server is accessible from Home Assistant
- Verify your credentials are correct in the integration configuration
- Check Home Assistant logs for errors (`custom_components.fmd`)
- Ensure your device is sending location updates to the FMD server

### Integration won't load
- Reinstall or update the integration via the Marketplace/HACS, then restart Home Assistant (Python dependencies are managed automatically)
- Check for errors in Home Assistant logs during startup
- Try removing and re-adding the integration

### Known Limitations

**Location Updates:**
- ⏱️ Location polling is not real-time (minimum 1-minute interval)
- 🌍 Requires device to have internet connectivity
- 📡 GPS accuracy depends on device location (outdoors vs. indoors)
- ⚡ High frequency mode drains device battery faster

**Commands:**
- 📬 Commands are fire-and-forget (no confirmation from device)
- 🔄 Device must be online to receive commands
- ⏰ Command execution depends on device connectivity
- 🚫 No state feedback (can't query if Bluetooth is on/off)

**Photos:**
- 📸 Photo capture takes 15-30 seconds
- 💾 Photos remain on FMD server until manually deleted
- 📁 No automatic photo cleanup (must delete manually)
- 🖼️ EXIF timestamps may be missing from some photos

**Permissions:**
- ⚠️ Bluetooth control requires Android 12+ BLUETOOTH_CONNECT permission
- ⚠️ DND/Ringer control requires Do Not Disturb Access permission
- ⚠️ Some features may not work on all Android versions

**Device Wipe:**
- 🚨 Cannot be undone once device receives command
- ⏱️ Execution time depends on device (immediate to minutes)
- 📱 Requires device to be online to receive command
- 🔒 Device must have Device Admin permission granted to FMD app

## Version History

Per-release notes live on the [GitHub Releases](https://github.com/devinslick/home-assistant-fmd/releases) page. Historical notes for the v0.5.0 – v1.1.4 era are archived in [docs/VERSION_HISTORY.md](docs/VERSION_HISTORY.md).

## Frequently Asked Questions (FAQ)

**Q: Do I need to run my own FMD server?**
A: Hosting your own is preferred but this integration can be used with the official hosted FMD server ([server.fmd-foss.org](https://server.fmd-foss.org/)).  To host your own please see [FMD Server setup](https://gitlab.com/fmd-foss/fmd-server).

**Q: Does this work without the FMD Android app?**
A: No, you must install the FMD Android app on the device you want to track. The app communicates with the FMD server though, not directly with the android app!

**Q: Can I track multiple devices?**
A: Yes! Add a new integration instance for each device. Each device gets its own set of entities.

**Q: Why is my location not updating?**
A: Check: 1) Device has internet, 2) FMD app is running, 3) Location permissions granted, 4) Device is sending data to server (check FMD server logs).  If you aren't seeing location data with this integration, first login to the FMD server directly to see if the data has actually been sent there.

**Q: How do I know if a command was received?**
A: Commands are fire-and-forget. Check device physically or use another method to confirm. There's no acknowledgment from the device.

**Q: Can I see Bluetooth/DND state in Home Assistant?**
A: No, FMD doesn't support querying device state. Commands are one-way only.  You can, however, configure the official Home Assistant App to enable sensors so it collects this information.

**Q: How much battery will this use on my android device?**
A: Normal mode: None, since it just polls the FMD server.
High-frequency mode: Can use significant battery depending on the location update type that is configured.  This will actively wake up the device every X minutes to request new or cached location information. See [Performance](#performance-and-resource-usage).

**Q: Where are photos stored?**
A: `/media/fmd/<device-id>/` (Docker/Core) or `/config/media/fmd/<device-id>/` (HAOS). Photos appear in Media Browser automatically.
They will not populate here automatically.  You'll need to click the Download button entity first.  If photos exist for that user, you'll see the photo_count entity reflect the number of saved photos.

**Q: Can I download photos older than the configured max?**
A: No, increase "Max Photos to Download" setting before pressing "Download Photos" to get more history.
If your photo_max_to_retain entity is configured with a value of 10 and you have 12 photos in your FMD account then the oldest 2 will be deleted when you click the Download button in Home Assistant.  This will only delete the copies in Home Assistant.  No changes will be made to your FMD account or the data stored there.

**Q: Is my data encrypted?**
A: It is encrypted on the FMD server but is not encrypted in Home Assistant.  Any users with access to Home Assistant will essentially have access to all of the features of FMD, including your photos and the ability to factory reset your device.  Use with caution!

**Q: What happens if I accidentally press the wipe button?**
A: Nothing! The safety switch must be enabled first. The wipe button is blocked by default.
If the safety switch is turned On and the Wipe/Execute button is pressed, a timer will begin that will factory reset your device in 60 seconds.

**Q: Can I undo a device wipe?**
A: No, device wipe is permanent. All data is erased. This is an FMD feature, not controllable by this integration.

**Q: Does this work on iOS/iPhone?**
A: No, FMD is Android-only. This integration only works with Android devices running the FMD app.

**Q: Can I use this for fleet/business tracking?**
A: Yes, the MIT License allows commercial use. Add one integration instance per device.

## Credits and Attribution

This integration would not exist without the excellent work of the **FMD-FOSS team**:

- **FMD Project**: https://fmd-foss.org
- **Created by**: [Nulide](http://nulide.de) (Founder)
- **Maintained by**: [Thore](https://thore.io) and the FMD-FOSS team
- **FMD Android App**: https://gitlab.com/fmd-foss/fmd-android
- **FMD Server**: https://gitlab.com/fmd-foss/fmd-server
- **FMD Home Assistant Integration**: https://github.com/devinslick/home-assistant-fmd

**Thank you** to Nulide, Thore, and all FMD contributors for creating this privacy-respecting, open source device tracking solution!

This integration is a third-party client that communicates with FMD servers. It is not affiliated with or endorsed by the FMD-FOSS project. For full attribution details, see [CREDITS.md](CREDITS.md).

### Supporting FMD

If you find this integration useful, please support the FMD project:
- ⭐ Star the [FMD repositories](https://gitlab.com/fmd-foss) on GitLab
- 📝 Contribute to the FMD project
- 📢 Spread the word about FMD

## Contributions

Contributions to this Home Assistant integration are welcome! If you have any ideas, suggestions, or bug reports, please open an issue or submit a pull request.

### Development
This integration uses:
- Async/await for all I/O operations
- aiohttp for HTTP communication
- RSA-3072 encryption for key exchange
- AES-GCM for data encryption
- Argon2id for password hashing

## License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

This integration is completely free and open source. You are free to use, modify, and distribute it according to the terms of the MIT License.

### What this means:
- ✅ **Free to use** for personal or commercial purposes
- ✅ **Free to modify** and create derivative works
- ✅ **Free to distribute** original or modified versions
- ✅ **No warranty** - provided "as is"
- ✅ **Attribution appreciated** but not legally required
