# WebGCS - Complete Product Requirements Document (Replit Edition)

## Executive Summary

WebGCS is a production-ready, safety-critical web-based ground control station for MAVLink-compatible drones. The system provides comprehensive drone control through a browser interface with real-time telemetry, flight controls, mission planning capabilities, and a professional Primary Flight Display (VFR HUD).

## Project Overview

### Core Purpose
- **Safety-Critical System**: Production-ready ground control station for drone operations
- **Real-Time Control**: Live telemetry, flight controls, and mission planning
- **Professional Display**: Glass cockpit-style VFR HUD with 15 specific components
- **Web-Based**: Browser interface accessible from any device
- **MAVLink Compatible**: Works with ArduPilot, PX4, and other MAVLink drones

### Key Features
- Real-time telemetry display at 10Hz
- Professional Primary Flight Display (VFR HUD) with artificial horizon in top-left quarter
- **Real OpenStreetMap with Leaflet**: Interactive map with actual street tiles taking right half of screen
- Flight control buttons (ARM, DISARM, TAKEOFF, LAND, RTL, mode changes)
- Safety confirmations for critical operations
- Mission and geofence management
- Offline map tile support
- **Heartbeat audio feedback**: Audio beep played ONLY on HEARTBEAT messages (1Hz rate)
- **Heartbeat visual indicator**: Animated heart icon that pulses with each heartbeat
- Voice announcements and configurable audio feedback
- Multi-device responsive design with Bootstrap 5
- **Offline functionality**: Works without internet (local Bootstrap assets, offline maps)
- **Efficient updates**: Partial UI updates without full page reloads

## Development Setup

### Environment Requirements
- Python 3.8+ with asyncio support
- Flask and Flask-SocketIO for web application
- PyMAVLink for drone communication
- Playwright for UI testing
- **Bootstrap 5** for responsive UI framework
- Standard web development tools

### Configuration Requirements
- Drone connection parameters (IP/port)
- Web server port configuration
- Logging level settings
- Audio feedback controls
- Heartbeat rate specification
- Map tiles storage location
- **Local Bootstrap assets**: Bootstrap 5 CSS/JS files stored locally in project
- **Offline capability**: All web dependencies available without internet

## Architecture Requirements

### Critical Constraints
- **File Size Limit**: NO file may exceed 200 lines (strict enforcement)
- **Modular Design**: Break large files immediately into smaller modules
- **Single Responsibility**: Each component should have one clear purpose
- **Maximum Function Length**: 50 lines per function

### Performance Requirements
- **Telemetry Update Rate**: 10Hz to web interface
- **Logging Latency**: <1ms per log entry
- **End-to-End Telemetry Latency**: <100ms
- **Command Acknowledgment Timeout**: <5 seconds
- **Connection Establishment**: <5 seconds

### Safety Requirements
- **Confirmation Dialogs**: ARM, DISARM, TAKEOFF require explicit confirmation
- **Command Tracking**: All commands tracked with acknowledgment verification
- **Timeout Handling**: Automatic timeout for unacknowledged commands
- **Connection Monitoring**: Automatic detection of connection loss
- **Fail-Safe Behaviors**: Safe defaults on communication failure

## VFR HUD Specifications (Primary Flight Display)

### Canvas Requirements
- **Size**: 800x600px canvas
- **Update Rate**: 10Hz minimum for smooth animation
- **Styling**: Professional glass cockpit appearance
- **Background**: Sky blue above horizon, grass green below

### 15 Required Components

Based on reference specifications, implement exactly these components:

1. **Airspeed Tape** (Left Side, 60px wide)
   - Vertical tape with black background, white text
   - Values: 10, 5, 0 (descending)
   - Current speed highlighted in black box with white border
   - White horizontal tick marks
   - Font: Arial Bold, 14px

2. **Crosstrack Error & Turn Rate** (Top Center Left)
   - Small green rectangular bars above heading tape
   - Turn rate indicator "T" with directional arrow
   - Green when on track, red when off

3. **Heading Tape** (Top Horizontal, Full Width)
   - Continuous horizontal tape: 215°-W-285°-304°-NW-330°-345°
   - Blue background with white text
   - Current heading in orange box with black border
   - Cardinal directions: N, NE, E, SE, S, SW, W, NW

4. **Bank Angle Arc** (Top Center Arc)
   - Semi-circular arc: 60°-45°-30°-20°-10°-0-10°-20°-30°-45°-60°
   - Orange triangle pointer showing current bank angle
   - Arc radius: ~140px from center

5. **Telemetry Link Quality** (Top Right Corner)
   - Format: "XX%" (signal strength)
   - Green background box with white text
   - Font: Arial Bold, 14px

6. **GPS Time** (Top Right, Below Link Quality)
   - Format: "HH:MM:SS" (UTC time)
   - White text on transparent background
   - Font: Arial, 12px

7. **Altitude Tape** (Right Side, 70px wide)
   - Vertical tape: 10, 5, 0, -5, -10
   - Black background with white text
   - Current altitude in black box
   - Blue vertical bar for climb/descent rate

8. **Airspeed Readout** (Bottom Left, First Line)
   - Format: "AS 0.0" (Airspeed in m/s)
   - White text on green background box
   - Font: Arial Bold, 12px

9. **Groundspeed Readout** (Bottom Left, Second Line)
   - Format: "GS 0.0" (Groundspeed in m/s)
   - White text on green background box
   - Font: Arial Bold, 12px

10. **Battery Status** (Bottom Left, Third Line)
    - Format: "Bat 10.00v 10%"
    - Color coding: Green >40%, Yellow 20-40%, Red <20%
    - Font: Arial Bold, 12px

11. **Artificial Horizon** (Center Rectangle)
    - **Full rectangular display filling center area**
    - Sky: Blue gradient (#87CEEB to #4682B4)
    - Ground: Green gradient (#8FBC8F to #556B2F)
    - Sharp horizontal horizon line (white, 2px thick)
    - Pitch ladder: White lines every 5° (-20° to +20°)
    - Horizon line tilts with roll angle

12. **Aircraft Symbol** (Fixed Center)
    - Orange/red chevron pointing upward
    - Fixed position in exact center
    - Wing-like horizontal lines extending left/right
    - Size: 30px wide, 20px tall
    - Always remains level regardless of aircraft attitude

13. **GPS Status** (Bottom Right)
    - Format: "GPS: No Fix" or "GPS: 3D Fix (12)"
    - Color coded: Red (No Fix), Yellow (2D Fix), Green (3D Fix)
    - Font: Arial Bold, 12px

14. **Distance to Waypoint** (Bottom Center)
    - Format: "0>0°" (Distance > Bearing)
    - White text on dark background
    - Font: Arial Bold, 12px

15. **Flight Mode** (Bottom Right Corner)
    - Format: "Stabilize" or current flight mode
    - Large white text on semi-transparent dark background
    - Font: Arial Bold, 16px

### Status Overlays
- **DISARMED Status**: Large red text "DISARMED" centered over horizon
- **ARMED Status**: Large green text "ARMED" centered over horizon

## User Interface Layout

### Bootstrap 5 Responsive Design
- **Framework**: Use Bootstrap 5 for responsive grid system and professional UI components
- **Grid Layout**: Bootstrap container-fluid with responsive columns for different screen sizes
- **Component Styling**: Bootstrap buttons, forms, cards, alerts, and navigation components
- **Responsive Breakpoints**: Adapt layout for desktop, tablet, and mobile devices
- **Professional Appearance**: Clean, modern interface using Bootstrap's design system
- **🚨 OFFLINE REQUIREMENT**: All Bootstrap 5 assets (CSS, JS) MUST be locally cached/bundled
- **No CDN Dependencies**: Do not use Bootstrap CDN links - download and serve locally
- **Internet Independence**: Website must work without internet access for Bootstrap assets

### **🚨 CRITICAL RESPONSIVE LAYOUT REQUIREMENT**
- **Viewport Adaptability**: The Bootstrap layout MUST be fully responsive and automatically adjust dimensions
- **HUD Visibility**: The VFR HUD and ALL control buttons/info panels MUST remain visible within the viewport at all screen sizes
- **Map Visibility**: The interactive map MUST remain fully visible and functional within the viewport at all screen sizes
- **No Content Overflow**: NO UI elements should be cut off, hidden, or require horizontal scrolling on any supported device
- **Minimum Viewport**: Layout must work properly down to 576px width (Bootstrap's smallest breakpoint)
- **Dynamic Sizing**: Components must scale proportionally to fit available viewport space
- **Content Priority**: All essential flight control elements must remain accessible and visible regardless of screen size

### **🚨 SIMPLIFIED LAYOUT REQUIREMENTS - PASS/FAIL**
- **VFR HUD Position**: MUST be positioned in the top-left 25% of the screen (any size within that quarter is acceptable)
- **Map Position**: MUST be positioned in the right half of screen (50% of total screen space)
- **Controls Position**: Below HUD in remaining bottom-left area
- **Pass/Fail Criteria**:
  - ✅ PASS: HUD is anywhere within top-left 25% of viewport
  - ❌ FAIL: HUD extends outside the top-left 25% boundary
  - ✅ PASS: Map is anywhere within right 50% of viewport
  - ❌ FAIL: Map extends outside the right 50% boundary

### Main Interface Components
- **Primary Flight Display (VFR HUD)**: Bootstrap card in TOP-LEFT quarter containing responsive canvas with artificial horizon, flight tapes, and all 15 required components
- **Interactive Map**: Bootstrap card taking RIGHT HALF of screen with **REAL OpenStreetMap tiles using Leaflet**, drone position, home marker, target markers, and click-to-fly functionality
- **Connection Panel**: Bootstrap form below HUD with input groups for IP/port, styled buttons for Connect/Disconnect, connection status badges, heartbeat indicator
- **Flight Controls**: Bootstrap button groups below HUD for ARM, DISARM, TAKEOFF (with input group for altitude), LAND, RTL, and styled dropdown for flight mode selection
- **Navigation Panel**: Bootstrap form below HUD with input groups for latitude, longitude, altitude and styled action buttons
- **Request Panel**: Bootstrap button toolbar below HUD for geofence and mission request buttons
- **Message Log**: Bootstrap card below HUD with scrollable body containing timestamped system messages

## MAVLink Integration

### Connection Management
- TCP connection to drone (default: 172.233.128.95:5678)
- Automatic reconnection on connection loss
- Heartbeat monitoring (expected at 1Hz - every 1 second)
- Connection status propagation to all UI components
- **Heartbeat Visual Indicator**: Animated heart icon (❤️) that beats/pulses when heartbeat received
- **Heartbeat Audio Feedback**: Audio beep sound played every time heartbeat message received
- **Heartbeat Counter**: Display incrementing counter showing total heartbeats received

### Message Handling
**Incoming Messages:**
- `HEARTBEAT` - Connection monitoring, system status (received at 1Hz rate)
- `GLOBAL_POSITION_INT` - GPS position data
- `ATTITUDE` - Roll, pitch, yaw orientation
- `VFR_HUD` - Airspeed, groundspeed, heading, throttle
- `BATTERY_STATUS` - Voltage, current, remaining capacity
- `COMMAND_ACK` - Command acknowledgments
- `GPS_RAW_INT` - GPS status and satellite count
- `SYS_STATUS` - System health and diagnostics

**Outgoing Commands:**
- `MAV_CMD_COMPONENT_ARM_DISARM` - ARM/DISARM
- `MAV_CMD_NAV_TAKEOFF` - Takeoff with altitude
- `MAV_CMD_NAV_LAND` - Immediate landing
- `MAV_CMD_NAV_RETURN_TO_LAUNCH` - Return to home
- `MAV_CMD_DO_SET_MODE` - Flight mode changes
- `MAV_CMD_DO_REPOSITION` - Go-to waypoint navigation

### Thread Safety
- All MAVLink operations must be thread-safe
- Concurrent message processing support
- Shared state protection with appropriate locking

## Flask-SocketIO Implementation

### Server Components
- Flask application factory pattern for modular design
- SocketIO event handlers for real-time communication
- Client connection/disconnection management
- Drone command processing and validation
- Telemetry streaming at 10Hz rate

### Client-Side JavaScript
- Connection management with automatic reconnection
- Real-time telemetry updates and PFD rendering
- Interactive controls and user input handling with Bootstrap validation
- Map integration with click-to-fly functionality
- Audio feedback and visual indicator management
- Bootstrap component interaction (modals, alerts, tooltips)
- Responsive behavior across different screen sizes

## Testing Requirements

### Test Philosophy
**🚨 CRITICAL: PLAYWRIGHT MCP UI TESTING ONLY 🚨**

All tests must use Playwright MCP to interact with the actual website UI:
- ✅ **REQUIRED**: Launch website using Playwright MCP browser automation
- ✅ **REQUIRED**: Click actual buttons and interact with real UI elements via Playwright
- ✅ **REQUIRED**: Verify visual changes and data updates in browser using Playwright selectors
- ✅ **REQUIRED**: Complete user workflows through website interface with Playwright automation
- ✅ **REQUIRED**: Real MAVLink connection to virtual drone observed through browser UI
- ✅ **REQUIRED**: Tests FAIL when functionality is broken in the browser interface
- ❌ **PROHIBITED**: Backend-only testing without browser interaction
- ❌ **PROHIBITED**: Mock tests that fake UI responses
- ❌ **PROHIBITED**: Server code testing in isolation without UI validation

**🎭 MANDATORY: PLAYWRIGHT MCP FOR ALL UI INTERACTIONS**
- **LAUNCH BROWSER**: Use Playwright MCP to open browser and navigate to website
- **AUTOMATE CLICKS**: Use Playwright to click buttons, fill forms, and interact with UI
- **VERIFY BROWSER STATE**: Use Playwright selectors to verify visual elements and data updates
- **NO MANUAL TESTING**: All UI interactions must be automated through Playwright MCP
- **END-TO-END BROWSER VALIDATION**: Test complete user workflows through automated browser interaction

### Test Environment Setup
**🚨 CRITICAL: PLAYWRIGHT MCP BROWSER AUTOMATION REQUIRED FOR ALL TESTS**
- **Website MUST be deployed and running**: Website accessible via Playwright browser automation
- **Playwright MCP required**: Use Playwright MCP to launch browser and navigate to website
- **Automated UI interaction**: Playwright scripts to click buttons, fill forms, observe visual changes
- **Server must remain running**: Keep web application running during all Playwright testing phases
- **Real drone connection**: Use Playwright to connect to virtual drone (IP: 172.233.128.95, Port: 5678) via UI
- **Default IP validation**: Use Playwright selectors to verify 172.233.128.95:5678 appears as default in connection form
- **End-to-end browser automation**: Complete user experience testing through Playwright MCP automation

### 7 Testing Phases (50+ Tests Total)

#### Phase 1: MAVLink Foundation (Tests 001-003)
**Backend connectivity and protocol implementation**
- TEST-001: Basic connection to virtual drone
  * Establish TCP connection to 172.233.128.95:5678
  * Verify MAVLink handshake and protocol detection
  * Test connection timeout handling
- TEST-002: Heartbeat message reception
  * Receive HEARTBEAT messages at 1Hz (every 1 second)
  * Parse system ID, component ID, and vehicle type
  * Test heartbeat timeout detection
  * Verify heartbeat animation triggers on message receipt
  * **🔊 HEARTBEAT AUDIO STRICT TEST**: Audio beep ONLY plays for HEARTBEAT messages, NOT other MAVLink messages
  * **🚨 CRITICAL**: Test that ATTITUDE, GLOBAL_POSITION_INT, VFR_HUD messages do NOT trigger audio
- TEST-003: Telemetry/message processing
  * Process ATTITUDE, GLOBAL_POSITION_INT, VFR_HUD messages
  * Validate message parsing and data extraction
  * Test message rate monitoring (10Hz target)

**Gate Criteria**: All 3 tests must pass before Phase 2

#### Phase 2: Web Interface Foundation (Tests 004-008)
**Flask-SocketIO application and real-time communication**

**🚨 CRITICAL: Deploy Website Early for Playwright MCP Testing**
- **MANDATORY FIRST STEP**: Deploy website and ensure Playwright MCP browser accessibility
- **PLAYWRIGHT ACCESSIBILITY REQUIRED**: Website MUST be accessible via Playwright MCP automation
- **ALL SUBSEQUENT TESTS REQUIRE PLAYWRIGHT UI**: Every test from Phase 2 onwards must use Playwright MCP to interact with website
- **NO SERVER-ONLY TESTING**: Tests must use Playwright to click buttons and interact with web interface, not test backend code

- TEST-004: SocketIO version compatibility **[MANDATORY FIRST]**
  * Validate client/server version compatibility
  * Prevent "Not connected to WebGCS server" popup
  * Test real user behavior with immediate button clicks
- TEST-004a: **Default IP Address UI Validation**
  * **🎭 PLAYWRIGHT MCP TESTING**: Use Playwright MCP to open website in browser
  * **📋 PLAYWRIGHT SELECTORS**: Use Playwright to read IP address field value in connection form
  * **✅ VERIFY DEFAULT**: Use Playwright to confirm IP field shows "172.233.128.95" as default value
  * **✅ VERIFY PORT**: Use Playwright to confirm port field shows "5678" as default value
  * **🚨 CRITICAL**: Must use Playwright MCP automation, NOT manual browser testing or backend code inspection
- TEST-005: Flask-SocketIO server startup
  * Start Flask web application
  * Verify SocketIO integration
  * Test static file serving and template rendering
- TEST-006: SocketIO real-time connection
  * Establish SocketIO connection between client and server
  * Test event emission and reception
  * Verify real-time data flow
- TEST-007: Basic telemetry streaming
  * Stream telemetry data from drone to web interface
  * Verify 10Hz update rate
  * Test data flow: Drone → MAVLink → Backend → SocketIO → Frontend
- TEST-008: Connection form pre-population validation
  * **🎭 PLAYWRIGHT UI VERIFICATION**: Use Playwright MCP to load website and inspect connection form fields
  * **📝 PLAYWRIGHT SELECTORS**: Use Playwright to verify IP field contains "172.233.128.95" and port field contains "5678"
  * **👁️ AUTOMATED CONFIRMATION**: Use Playwright automation to confirm default values are visible in browser interface

**Gate Criteria**: All 5 tests must pass (including default IP validation) AND website deployed before Phase 3

#### Phase 3: Performance & Safety (Tests 009-012)
**System performance optimization and safety mechanisms**
- TEST-009: Logging performance <1ms
  * Benchmark logging latency under load
  * Verify <1ms per log entry requirement
  * Test concurrent logging performance
- TEST-010: Telemetry latency <100ms
  * Measure end-to-end telemetry latency
  * Test: Drone message → Web display update
  * Verify <100ms requirement maintained
- TEST-011: Command safety mechanisms
  * Test safety confirmation dialogs
  * Verify command timeout handling
  * Test fail-safe behaviors on communication loss
- TEST-012: Integration workflow
  * End-to-end system integration test
  * Complete workflow: Connect → Arm → Command → Telemetry
  * Performance validation under operational load

**Gate Criteria**: All 4 tests must pass before Phase 4

#### Phase 4: Connection Status & Disconnect Testing (Tests 013-042)
**🚨 CRITICAL: CONNECTION STATUS VISIBILITY & DISCONNECT FUNCTIONALITY**

These tests prevent the connection status visibility and disconnect functionality issues discovered in debugging:

**Connection Status Visibility Tests (Tests 013-018):**
- TEST-013: **Connection Status Text Readability**
  * **🎭 PLAYWRIGHT VISUAL TESTING**: Use Playwright MCP to load website and measure status text size
  * **📏 PLAYWRIGHT FONT SIZE**: Use Playwright to verify connection status text is at least 1.2em (large enough to read)
  * **📊 PLAYWRIGHT FONT WEIGHT**: Use Playwright to verify status text is bold (font-weight: bold)
  * **🎯 PLAYWRIGHT VISIBILITY**: Use Playwright to verify status text contrasts clearly with background
  * **🚨 CRITICAL**: Test FAILS if status text is too small, too light, or hard to read
  * **📱 PLAYWRIGHT RESPONSIVE**: Test status visibility on mobile, tablet, and desktop screen sizes

- TEST-014: **Connection Status Position & Layout**
  * **🎭 PLAYWRIGHT LAYOUT TESTING**: Use Playwright to verify status appears in top-right navigation area
  * **📍 PLAYWRIGHT POSITIONING**: Use Playwright to confirm status is prominently positioned and not hidden
  * **👁️ PLAYWRIGHT USER PERSPECTIVE**: Use Playwright to simulate user scanning for connection status
  * **🚨 CRITICAL**: Test FAILS if status is buried, hidden, or in unclear location

- TEST-015: **Connection Status Color Coding**
  * **🎭 PLAYWRIGHT COLOR TESTING**: Use Playwright to verify "Connected" shows green styling
  * **🎭 PLAYWRIGHT DISCONNECT COLOR**: Use Playwright to verify "Disconnected" shows red/warning styling
  * **🎨 PLAYWRIGHT VISUAL DISTINCTION**: Use Playwright to confirm clear visual difference between states
  * **🚨 CRITICAL**: Test FAILS if connection states look identical or unclear

- TEST-016: **Connection Status Real-Time Updates**
  * **🎭 PLAYWRIGHT REAL-TIME TESTING**: Use Playwright to watch status change from "Disconnected" to "Connected"
  * **⚡ PLAYWRIGHT UPDATE SPEED**: Use Playwright to verify status updates within 2 seconds of connection
  * **🔄 PLAYWRIGHT NO PAGE RELOAD**: Use Playwright to confirm status updates without full page refresh
  * **🚨 CRITICAL**: Test FAILS if status doesn't update or updates too slowly

- TEST-017: **Heartbeat Counter Visibility**
  * **🎭 PLAYWRIGHT COUNTER TESTING**: Use Playwright to verify heartbeat counter is prominently displayed
  * **📊 PLAYWRIGHT INCREMENTING**: Use Playwright to watch counter increment with each heartbeat
  * **👁️ PLAYWRIGHT USER FEEDBACK**: Use Playwright to confirm users can easily see connection activity
  * **🚨 CRITICAL**: Test FAILS if heartbeat counter is missing, hidden, or not updating

- TEST-018: **Multi-Device Status Visibility**
  * **🎭 PLAYWRIGHT RESPONSIVE TESTING**: Use Playwright to test status visibility on phone, tablet, desktop
  * **📱 PLAYWRIGHT MOBILE LAYOUT**: Use Playwright to verify status remains visible on small screens
  * **🖥️ PLAYWRIGHT DESKTOP LAYOUT**: Use Playwright to verify status positioning on large screens
  * **🚨 CRITICAL**: Test FAILS if status becomes invisible or unreadable on any device size

**Disconnect Functionality Tests (Tests 019-030):**
- TEST-019: **Disconnect Button Click Detection**
  * **🎭 PLAYWRIGHT CLICK TESTING**: Use Playwright to click disconnect button and verify click registration
  * **📝 PLAYWRIGHT CONSOLE MONITORING**: Use Playwright to verify "Disconnect button clicked" appears in console
  * **🚨 CRITICAL**: Test FAILS if disconnect button click doesn't register or reach JavaScript

- TEST-020: **Disconnect Event Server Reception**
  * **🎭 PLAYWRIGHT SERVER LOG MONITORING**: Use Playwright testing while monitoring server logs
  * **📋 PLAYWRIGHT LOG VERIFICATION**: Use Playwright to verify "Disconnect request received" appears in server logs
  * **🔌 PLAYWRIGHT EVENT FLOW**: Use Playwright to confirm SocketIO event reaches server-side handler
  * **🚨 CRITICAL**: Test FAILS if disconnect event doesn't reach server

- TEST-021: **Server-Side Disconnect Execution**
  * **🎭 PLAYWRIGHT BACKEND MONITORING**: Use Playwright testing while verifying server disconnects from drone
  * **📊 PLAYWRIGHT HEARTBEAT CESSATION**: Use Playwright to verify heartbeats stop flowing after disconnect
  * **🔌 PLAYWRIGHT CONNECTION TERMINATION**: Use Playwright to confirm server closes MAVLink connection
  * **🚨 CRITICAL**: Test FAILS if server doesn't actually disconnect from drone

- TEST-022: **Disconnect Status Event Emission**
  * **🎭 PLAYWRIGHT EVENT MONITORING**: Use Playwright to verify server emits connection_status event
  * **📝 PLAYWRIGHT SERVER LOGS**: Use Playwright testing while confirming "Emitting disconnection status" in logs
  * **📡 PLAYWRIGHT EVENT BROADCAST**: Use Playwright to verify server attempts to send status to client
  * **🚨 CRITICAL**: Test FAILS if server doesn't emit disconnect status events

- TEST-023: **Client Disconnect Event Reception**
  * **🎭 PLAYWRIGHT CLIENT MONITORING**: Use Playwright to monitor browser console for connection_status events
  * **📋 PLAYWRIGHT CONSOLE LOGS**: Use Playwright to verify "Received connection_status event: {status: disconnected}" appears
  * **🔄 PLAYWRIGHT EVENT DELIVERY**: Use Playwright to confirm client receives server disconnect events
  * **🚨 CRITICAL**: Test FAILS if client doesn't receive disconnect status from server

- TEST-024: **UI Status Update After Disconnect**
  * **🎭 PLAYWRIGHT STATUS CHANGE TESTING**: Use Playwright to verify status changes from "Connected" to "Disconnected"
  * **⚡ PLAYWRIGHT UPDATE TIMING**: Use Playwright to confirm status updates within 5 seconds of disconnect click
  * **👁️ PLAYWRIGHT VISUAL CONFIRMATION**: Use Playwright to verify user can clearly see disconnected state
  * **🚨 CRITICAL**: Test FAILS if UI status doesn't update to show disconnected state

- TEST-025: **Button State Update After Disconnect**
  * **🎭 PLAYWRIGHT BUTTON STATE TESTING**: Use Playwright to verify Connect button becomes enabled after disconnect
  * **🔘 PLAYWRIGHT DISCONNECT BUTTON**: Use Playwright to verify Disconnect button becomes disabled after disconnect
  * **🎯 PLAYWRIGHT USER WORKFLOW**: Use Playwright to confirm users can reconnect after disconnecting
  * **🚨 CRITICAL**: Test FAILS if button states don't update correctly

- TEST-026: **Heartbeat Monitoring Disconnect Detection**
  * **🎭 PLAYWRIGHT HEARTBEAT MONITORING**: Use Playwright to test heartbeat-based disconnect detection
  * **⏱️ PLAYWRIGHT TIMEOUT DETECTION**: Use Playwright to verify UI detects when heartbeats stop (within 6 seconds)
  * **🔍 PLAYWRIGHT BACKUP DETECTION**: Use Playwright to confirm disconnect detection works even if events fail
  * **🚨 CRITICAL**: Test FAILS if UI doesn't detect disconnect when heartbeats stop

- TEST-027: **Complete Connect-Disconnect Cycle**
  * **🎭 PLAYWRIGHT FULL CYCLE TESTING**: Use Playwright to test: Disconnected → Connect → Connected → Disconnect → Disconnected
  * **🔄 PLAYWRIGHT CYCLE VERIFICATION**: Use Playwright to verify each state transition works correctly
  * **📊 PLAYWRIGHT STATUS ACCURACY**: Use Playwright to confirm status matches actual connection state throughout cycle
  * **🚨 CRITICAL**: Test FAILS if any step in the connect-disconnect cycle fails

- TEST-028: **Disconnect Robustness Testing**
  * **🎭 PLAYWRIGHT STRESS TESTING**: Use Playwright to test rapid connect/disconnect cycles
  * **⚡ PLAYWRIGHT MULTIPLE CLICKS**: Use Playwright to test multiple disconnect clicks don't break system
  * **🔌 PLAYWRIGHT CONNECTION RECOVERY**: Use Playwright to test reconnection after various disconnect scenarios
  * **🚨 CRITICAL**: Test FAILS if disconnect functionality becomes unreliable under stress

- TEST-029: **Cross-Browser Disconnect Testing**
  * **🎭 PLAYWRIGHT BROWSER COMPATIBILITY**: Use Playwright to test disconnect in Chrome, Firefox, Safari
  * **🌐 PLAYWRIGHT SOCKETIO COMPATIBILITY**: Use Playwright to verify SocketIO disconnect events work across browsers
  * **📱 PLAYWRIGHT MOBILE DISCONNECT**: Use Playwright to test disconnect functionality on mobile browsers
  * **🚨 CRITICAL**: Test FAILS if disconnect doesn't work consistently across browsers

- TEST-030: **Disconnect Error Handling**
  * **🎭 PLAYWRIGHT ERROR SCENARIO TESTING**: Use Playwright to test disconnect when server is unreachable
  * **⚠️ PLAYWRIGHT ERROR MESSAGES**: Use Playwright to verify appropriate error messages display
  * **🛡️ PLAYWRIGHT GRACEFUL DEGRADATION**: Use Playwright to confirm UI remains functional after disconnect errors
  * **🚨 CRITICAL**: Test FAILS if disconnect errors break the UI or leave system in inconsistent state

**Real MAVLink Connection Tests (Tests 031-042):**
- TEST-031: **Real MAVLink Connection Validation**
  * **🎭 PLAYWRIGHT TESTING**: Use Playwright MCP to open website, click Connect button, observe UI changes with selectors
  * **🎭 AUTOMATED VERIFICATION**: Use Playwright to monitor heartbeat visual indicator pulse at 1Hz in browser
  * **🔊 STRICT AUDIO TESTING**: Use Playwright to verify heartbeat audio beep ONLY on HEARTBEAT messages
  * **❌ AUDIO PROHIBITION**: Use Playwright to verify NO audio on ATTITUDE, POSITION, or other MAVLink messages
  * **🎭 UI VALIDATION**: Use Playwright selectors to see heartbeat counter increment in connection panel

- TEST-032: **Website Heartbeat Rate Validation**
  * **🎭 PLAYWRIGHT BROWSER TESTING**: Use Playwright MCP to open website and connect to drone
  * **⏱️ AUTOMATED AUDIO TIMING**: Use Playwright to count audio beeps over 30 seconds - should be exactly 30 beeps
  * **📊 PLAYWRIGHT COUNTER MONITORING**: Use Playwright selectors to watch heartbeat counter increment exactly once per second
  * **🚨 STRICT TIMING**: Test FAILS if heartbeat rate is not 1Hz (±0.1 second tolerance)
  * **📋 REAL DATA ONLY**: No mock heartbeats - must use actual MAVLink HEARTBEAT messages via Playwright UI validation

- TEST-033: **Telemetry Data Flow Validation**
  * **🎭 PLAYWRIGHT TELEMETRY TESTING**: Use Playwright to verify real telemetry data flows to UI
  * **📊 PLAYWRIGHT HUD UPDATES**: Use Playwright to watch VFR HUD components update with real data
  * **🔄 PLAYWRIGHT REAL-TIME**: Use Playwright to verify 10Hz update rate in browser interface
  * **🚨 CRITICAL**: Test FAILS if telemetry doesn't flow or updates are too slow

- TEST-034: **GPS Validation**
  * **🎭 PLAYWRIGHT BROWSER TESTING**: Use Playwright MCP to connect to drone and observe GPS data in browser
  * **📍 REAL COORDINATES**: Use Playwright selectors to verify GPS coordinates are NOT (0,0) or placeholder values
  * **📊 PLAYWRIGHT TELEMETRY PANEL**: Use Playwright to confirm actual latitude/longitude display in telemetry panel
  * **🗺️ PLAYWRIGHT MAP POSITION**: Use Playwright to verify same GPS coordinates position drone marker on map
  * **🔄 AUTOMATED DATA FLOW**: Use Playwright to test complete flow: Drone → MAVLink → Backend → UI → Display
  * **🚨 REAL GPS ONLY**: Must use actual GLOBAL_POSITION_INT messages from drone validated via Playwright UI
  * **❌ NO MOCK DATA**: Playwright test FAILS if coordinates are fake, default, or placeholder

- TEST-035: **Real Map Tiles Validation**
  * **🎭 PLAYWRIGHT BROWSER TESTING**: Use Playwright MCP to open website and observe map in browser interface
  * **🗺️ PLAYWRIGHT NO PLACEHOLDERS**: Use Playwright selectors to verify map shows real OpenStreetMap tiles with streets, buildings, labels
  * **❌ PLAYWRIGHT BLACK MAP PROHIBITION**: Playwright test FAILS if map shows black/blank background
  * **🚨 STRICT REQUIREMENT**: Use Playwright to verify Leaflet with real OSM tile servers
  * **📍 PLAYWRIGHT STREET VISIBILITY**: Use Playwright to zoom in and verify actual street names and geographic features visible
  * **💾 PLAYWRIGHT OFFLINE CAPABILITY**: Use Playwright to test map tiles load and cache for offline use

**Flight Control Tests:**
- TEST-036: **ARM Command Real Validation**
  * **🎭 PLAYWRIGHT ARM TESTING**: Use Playwright to click ARM button and verify safety dialog appears
  * **🛡️ PLAYWRIGHT SAFETY CONFIRMATION**: Use Playwright to confirm ARM safety dialog before execution
  * **✅ PLAYWRIGHT ARM SUCCESS**: Use Playwright to verify "ARMED" status appears on HUD after confirmation
  * **🚨 CRITICAL**: Test FAILS if ARM command doesn't reach drone or UI doesn't reflect armed state

- TEST-037: **DISARM Command Real Validation**
  * **🎭 PLAYWRIGHT DISARM TESTING**: Use Playwright to click DISARM button and verify execution
  * **🛡️ PLAYWRIGHT SAFETY CONFIRMATION**: Use Playwright to confirm DISARM safety dialog before execution
  * **❌ PLAYWRIGHT DISARM SUCCESS**: Use Playwright to verify "DISARMED" status appears on HUD after confirmation
  * **🚨 CRITICAL**: Test FAILS if DISARM command doesn't reach drone or UI doesn't reflect disarmed state

- TEST-038: **TAKEOFF Command Real Validation**
  * **🎭 PLAYWRIGHT TAKEOFF TESTING**: Use Playwright to click TAKEOFF button, set altitude, verify safety dialog
  * **🛡️ PLAYWRIGHT ALTITUDE INPUT**: Use Playwright to enter takeoff altitude and confirm in safety dialog
  * **🚁 PLAYWRIGHT TAKEOFF SUCCESS**: Use Playwright to verify altitude increases on HUD after takeoff command
  * **🚨 CRITICAL**: Test FAILS if TAKEOFF command doesn't execute or altitude doesn't increase

- TEST-039: **LAND Button Emergency Capability**
  * **🎭 PLAYWRIGHT LAND TESTING**: Use Playwright to click LAND button and verify immediate execution
  * **🚁 PLAYWRIGHT LAND COMMAND**: Use Playwright to verify LAND command reaches drone without additional confirmation
  * **⬇️ PLAYWRIGHT DESCENT**: Use Playwright to watch altitude decrease on HUD after LAND command
  * **🚨 CRITICAL**: Test FAILS if LAND doesn't execute immediately or altitude doesn't decrease

- TEST-040: **RTL (Return to Launch) Button**
  * **🎭 PLAYWRIGHT RTL TESTING**: Use Playwright to click RTL button and verify return to home sequence
  * **🏠 PLAYWRIGHT HOME RETURN**: Use Playwright to watch drone marker move toward home position on map
  * **📍 PLAYWRIGHT POSITION TRACKING**: Use Playwright to verify RTL navigation appears on HUD and map
  * **🚨 CRITICAL**: Test FAILS if RTL command doesn't execute or drone doesn't navigate home

- TEST-041: **Flight Mode Buttons Comprehensive**
  * **🎭 PLAYWRIGHT MODE TESTING**: Use Playwright to test all flight mode changes (STABILIZE, GUIDED, AUTO, etc.)
  * **📋 PLAYWRIGHT MODE DISPLAY**: Use Playwright to verify current flight mode displays correctly on HUD
  * **🔄 PLAYWRIGHT MODE SWITCHING**: Use Playwright to test switching between multiple flight modes
  * **🚨 CRITICAL**: Test FAILS if any flight mode change doesn't execute or display incorrectly

- TEST-042: **Navigation and Waypoint Testing**
  * **🎭 PLAYWRIGHT NAVIGATION TESTING**: Use Playwright to test GO TO waypoint functionality
  * **📍 PLAYWRIGHT WAYPOINT INPUT**: Use Playwright to enter coordinates and verify waypoint navigation
  * **🗺️ PLAYWRIGHT MAP NAVIGATION**: Use Playwright to click map to set waypoint and verify drone navigates
  * **🚨 CRITICAL**: Test FAILS if waypoint navigation doesn't work or drone doesn't follow commanded path

**Gate Criteria**: All 30 tests (013-042) must pass before Phase 5

#### Phase 5: Map and HUD Layout Validation (Tests 043-054)

**🖥️ CRITICAL: MAP AND HUD OVERLAP PREVENTION**

These tests prevent the map and HUD from overlapping, ensuring proper visual separation and usability:

**Map and HUD Positioning Tests (Tests 043-054):**
- **TEST-043: Map and HUD Horizontal Separation**
  * **📏 PLAYWRIGHT COLUMN VERIFICATION**: Use Playwright to verify left column (`.col-md-6` with HUD) and right column (`.col-md-6` with map) don't overlap horizontally
  * **📊 PLAYWRIGHT BOUNDING BOX CHECK**: Verify `#vfr-hud` canvas bounding box doesn't intersect with `#map` bounding box
  * **🎯 EXPECTED**: Map and HUD should be in separate columns with clear horizontal separation

- **TEST-044: HUD Top-Left 25% Position Validation**
  * **📐 PLAYWRIGHT POSITION CHECK**: Verify HUD (`#vfr-hud`) is positioned within top-left 25% of viewport
  * **📏 PLAYWRIGHT BOUNDARY VERIFICATION**: Check HUD bounding box falls within top-left quarter (x < viewport_width/2, y < viewport_height/2)
  * **🎯 PASS/FAIL CRITERIA**:
    - ✅ PASS: HUD entirely within top-left 25% of viewport
    - ❌ FAIL: Any part of HUD extends outside top-left 25% boundary

- **TEST-045: Map Right 50% Position Validation**
  * **📐 PLAYWRIGHT MAP POSITION**: Verify map (`#map`) is positioned within right 50% of viewport
  * **📏 PLAYWRIGHT MAP BOUNDS**: Check map bounding box falls within right half (x >= viewport_width/2)
  * **🎯 PASS/FAIL CRITERIA**:
    - ✅ PASS: Map entirely within right 50% of viewport
    - ❌ FAIL: Any part of map extends into left 50% of viewport

- **TEST-046: Responsive Layout Breakpoint Testing**
  * **📱 PLAYWRIGHT VIEWPORT RESIZE**: Test layout at different viewport sizes (1200px, 768px, 576px)
  * **📊 PLAYWRIGHT STACK VERIFICATION**: On mobile, verify columns stack vertically without overlap
  * **🎯 EXPECTED**: Elements should stack properly on smaller screens

- **TEST-047: Z-Index and Layer Separation**
  * **📐 PLAYWRIGHT Z-INDEX CHECK**: Verify no elements have conflicting z-index values causing overlap
  * **📏 PLAYWRIGHT VISUAL INSPECTION**: Check no visual elements from HUD appear over map area
  * **🎯 EXPECTED**: Each component should stay in its designated area

- **TEST-048: Bootstrap Grid Integrity**
  * **📐 PLAYWRIGHT GRID VALIDATION**: Verify `.row` and `.col-md-6` classes are properly applied
  * **📏 PLAYWRIGHT MARGIN/PADDING**: Check no excessive margins or padding cause overlap
  * **🎯 EXPECTED**: Bootstrap grid should maintain proper column separation

- **TEST-049: Card Panel Boundaries**
  * **📐 PLAYWRIGHT CARD BOUNDS**: Verify `.card.glass-panel` elements don't exceed column boundaries
  * **📏 PLAYWRIGHT CARD SPACING**: Check proper spacing between cards and containers
  * **🎯 EXPECTED**: All cards should stay within their respective columns

- **TEST-050: Content Overflow Prevention**
  * **📐 PLAYWRIGHT OVERFLOW CHECK**: Verify no content overflows from containers
  * **📏 PLAYWRIGHT SCROLL DETECTION**: Check if any elements require scrolling within their containers
  * **🎯 EXPECTED**: All content should fit within designated areas without overflow

- **TEST-051: HUD Canvas Scaling Validation**
  * **📐 PLAYWRIGHT CANVAS SCALING**: Test HUD canvas rendering at different screen sizes
  * **📏 PLAYWRIGHT ASPECT RATIO**: Verify canvas maintains proper aspect ratio when resized
  * **🎯 EXPECTED**: HUD should scale appropriately without affecting map area

- **TEST-052: Map Leaflet Container Sizing**
  * **📐 PLAYWRIGHT LEAFLET BOUNDS**: Verify Leaflet map properly initializes within container bounds
  * **📏 PLAYWRIGHT MAP TILES**: Check map tiles load correctly within designated space
  * **🎯 EXPECTED**: Leaflet map should render completely within map container

- **TEST-053: Interactive Element Positioning**
  * **📐 PLAYWRIGHT BUTTON PLACEMENT**: Verify control buttons don't extend beyond column boundaries
  * **📏 PLAYWRIGHT INPUT FIELDS**: Check input fields and dropdowns stay within containers
  * **🎯 EXPECTED**: All interactive elements should be accessible and properly positioned

- **TEST-054: Cross-Browser Layout Consistency**
  * **📐 PLAYWRIGHT MULTI-BROWSER**: Test layout in Chromium, Firefox, and Safari
  * **📏 PLAYWRIGHT RENDERING DIFFERENCES**: Check for browser-specific layout issues
  * **🎯 EXPECTED**: Layout should be consistent across all supported browsers

- **TEST-055: 🚨 CRITICAL RESPONSIVE LAYOUT COMPLIANCE**
  * **📱 PLAYWRIGHT VIEWPORT TESTING**: Test at multiple viewport sizes (1920x1080, 1366x768, 768x1024, 576x768, 375x667)
  * **👁️ HUD POSITION CHECK**: Verify VFR HUD remains in top-left 25% at ALL viewport sizes
  * **🗺️ MAP POSITION CHECK**: Verify map remains in right 50% at ALL viewport sizes
  * **📏 NO OVERFLOW DETECTION**: Ensure NO horizontal scrollbar appears at any viewport size
  * **🔧 CONTROL ACCESSIBILITY**: Verify ALL buttons, inputs, and dropdowns remain clickable and within viewport
  * **🎯 PASS/FAIL CRITERIA**:
    - ✅ PASS: HUD stays in top-left 25% at all viewport sizes
    - ✅ PASS: Map stays in right 50% at all viewport sizes
    - ✅ PASS: No horizontal scrollbar at any viewport size
    - ❌ FAIL: HUD extends outside top-left 25% boundary at any viewport size
    - ❌ FAIL: Map extends outside right 50% boundary at any viewport size
    - ❌ FAIL: Horizontal scrollbar appears at any viewport size

**Gate Criteria**: All 13 tests (043-055) must pass before Phase 5.5
  * **🚨 SIMPLIFIED POSITIONING**: HUD must stay in top-left 25%, Map must stay in right 50%
  * **📏 NO OVERLAP**: HUD and Map must not visually interfere with each other
  * **📐 RESPONSIVE DESIGN**: Layout must work correctly across all viewport sizes and browsers
  * **📱 NO HORIZONTAL SCROLL**: No horizontal scrollbar at any viewport size

#### Phase 5.5: Comprehensive MAVLink Protocol Validation (Tests 056-060)
**🛰️ CRITICAL: MAVLINK PROTOCOL IMPLEMENTATION VALIDATION**

These tests validate the core MAVLink protocol implementation using the comprehensive validation script:

**Comprehensive MAVLink Tests (Tests 056-060):**

- **TEST-056: MAVLink Basic Connectivity Validation**
  * **🔌 TCP CONNECTION**: Validate TCP socket connection to 172.233.128.95:5678
  * **📡 MAVLINK HANDSHAKE**: Verify MAVLink protocol handshake and system detection
  * **⏱️ CONNECTION TIMEOUT**: Test connection establishment within 5 seconds
  * **🧹 CLEANUP VALIDATION**: Verify proper connection cleanup on disconnect
  * **🎯 PASS/FAIL CRITERIA**:
    - ✅ PASS: TCP connection succeeds within 5 seconds
    - ✅ PASS: MAVLink protocol connection established
    - ✅ PASS: Connection cleanup succeeds without errors
    - ❌ FAIL: Any connection step fails or times out

- **TEST-057: Heartbeat Reception Compliance**
  * **❤️ HEARTBEAT FREQUENCY**: Monitor heartbeat messages for 15 seconds minimum
  * **📊 RATE VALIDATION**: Verify heartbeat rate meets MAVLink standard (1Hz ±0.2Hz)
  * **⏱️ TIMING CONSISTENCY**: Validate heartbeat timing intervals (0.8-1.2 seconds)
  * **📈 MESSAGE COUNT**: Require minimum 12 heartbeats in 15-second test period
  * **🎯 PASS/FAIL CRITERIA**:
    - ✅ PASS: Heartbeat rate 0.8-1.2 Hz (MAVLink compliant)
    - ✅ PASS: Minimum 12 heartbeats received in 15 seconds
    - ✅ PASS: Timing intervals consistent (±20% tolerance)
    - ❌ FAIL: Heartbeat rate outside acceptable range
    - ❌ FAIL: Insufficient heartbeat messages received

- **TEST-058: Telemetry Processing Validation**
  * **📊 MESSAGE TYPES**: Validate processing of core telemetry messages
  * **📈 DATA FLOW RATE**: Verify telemetry update rate (10Hz minimum)
  * **🔄 MESSAGE VARIETY**: Confirm ATTITUDE, GLOBAL_POSITION_INT, VFR_HUD processing
  * **📋 DATA CONTENT**: Validate telemetry data structure and content accuracy
  * **🎯 PASS/FAIL CRITERIA**:
    - ✅ PASS: Multiple message types processed (ATTITUDE, GLOBAL_POSITION_INT, VFR_HUD)
    - ✅ PASS: Total message rate ≥40Hz over 20-second test period
    - ✅ PASS: Data content validation for each message type
    - ❌ FAIL: Missing required message types
    - ❌ FAIL: Insufficient message processing rate

- **TEST-059: Message Timing Consistency**
  * **⏱️ TIMING ANALYSIS**: Analyze message timing patterns over 30 seconds
  * **📊 JITTER MEASUREMENT**: Measure timing jitter and consistency
  * **🔄 RATE STABILITY**: Verify stable message rates without significant gaps
  * **📈 PERFORMANCE METRICS**: Calculate timing statistics and performance
  * **🎯 PASS/FAIL CRITERIA**:
    - ✅ PASS: Message timing shows consistent patterns
    - ✅ PASS: Timing jitter within acceptable bounds
    - ✅ PASS: No significant message gaps or delays
    - ❌ FAIL: Excessive timing jitter or inconsistency

- **TEST-060: Connection Reliability Testing**
  * **🔄 MULTIPLE CYCLES**: Test 3 complete connect/disconnect cycles
  * **⏱️ CONNECTION SPEED**: Verify connection establishment speed (<100ms)
  * **🧹 CLEANUP RELIABILITY**: Test proper cleanup between connections
  * **💯 SUCCESS RATE**: Require 100% success rate for all connection cycles
  * **🎯 PASS/FAIL CRITERIA**:
    - ✅ PASS: All 3 connection cycles succeed without errors
    - ✅ PASS: Average connection time <100ms per cycle
    - ✅ PASS: Clean disconnection and resource cleanup
    - ❌ FAIL: Any connection cycle fails
    - ❌ FAIL: Resource leaks or cleanup failures

**Gate Criteria**: All 5 MAVLink tests (056-060) must pass before Phase 6
  * **🛰️ PROTOCOL COMPLIANCE**: MAVLink implementation must meet protocol standards
  * **❤️ HEARTBEAT VALIDATION**: Heartbeat rate must be within MAVLink specification
  * **📊 DATA FLOW**: Telemetry processing must meet performance requirements
  * **🔄 RELIABILITY**: Connection reliability must be 100% for production use

#### Phase 6: SocketIO Event Debugging Tests (Tests 061-068)
**🚨 CRITICAL: EVENT FLOW & SOCKETIO COMMUNICATION DEBUGGING**

These tests prevent SocketIO event delivery issues discovered in disconnect debugging:

- TEST-061: **SocketIO Connection Establishment**
  * **🎭 PLAYWRIGHT SOCKETIO TESTING**: Use Playwright to verify SocketIO connection establishment on page load
  * **🔌 PLAYWRIGHT CONNECTION VERIFICATION**: Use Playwright console to verify "SocketIO connected to WebGCS server" message
  * **📡 PLAYWRIGHT EVENT READINESS**: Use Playwright to confirm SocketIO events can be sent and received
  * **🚨 CRITICAL**: Test FAILS if SocketIO connection doesn't establish properly

- TEST-062: **Client to Server Event Flow**
  * **🎭 PLAYWRIGHT CLIENT-SERVER TESTING**: Use Playwright to test various client events reach server
  * **📝 PLAYWRIGHT SERVER LOG MONITORING**: Use Playwright while monitoring server logs for event reception
  * **🔄 PLAYWRIGHT BIDIRECTIONAL**: Use Playwright to verify events flow from client browser to server
  * **🚨 CRITICAL**: Test FAILS if client events don't reach server handlers

- TEST-063: **Server to Client Event Flow**
  * **🎭 PLAYWRIGHT SERVER-CLIENT TESTING**: Use Playwright to test server events reach client browser
  * **📋 PLAYWRIGHT CONSOLE MONITORING**: Use Playwright to monitor browser console for server event reception
  * **📡 PLAYWRIGHT EVENT DELIVERY**: Use Playwright to verify server events appear in client console
  * **🚨 CRITICAL**: Test FAILS if server events don't reach client browser

- TEST-064: **SocketIO Event Handler Registration**
  * **🎭 PLAYWRIGHT HANDLER TESTING**: Use Playwright to verify all SocketIO event handlers are properly registered
  * **📝 PLAYWRIGHT HANDLER VERIFICATION**: Use Playwright to test each event type (heartbeat, telemetry, connection_status, etc.)
  * **🔌 PLAYWRIGHT EVENT PROCESSING**: Use Playwright to confirm events trigger appropriate UI updates
  * **🚨 CRITICAL**: Test FAILS if any event handler doesn't process events correctly

- TEST-065: **SocketIO Namespace and Context Testing**
  * **🎭 PLAYWRIGHT NAMESPACE TESTING**: Use Playwright to verify SocketIO events work in correct namespace
  * **🔄 PLAYWRIGHT CONTEXT VERIFICATION**: Use Playwright to test event context and scope are maintained
  * **📡 PLAYWRIGHT EVENT ISOLATION**: Use Playwright to verify events don't interfere with each other
  * **🚨 CRITICAL**: Test FAILS if SocketIO namespace or context issues prevent event delivery

- TEST-066: **SocketIO Error Handling and Recovery**
  * **🎭 PLAYWRIGHT ERROR TESTING**: Use Playwright to test SocketIO error scenarios and recovery
  * **⚠️ PLAYWRIGHT ERROR DETECTION**: Use Playwright to verify error detection and user feedback
  * **🔄 PLAYWRIGHT RECONNECTION**: Use Playwright to test automatic reconnection after SocketIO failures
  * **🚨 CRITICAL**: Test FAILS if SocketIO errors aren't handled gracefully

- TEST-067: **Real-Time Event Timing**
  * **🎭 PLAYWRIGHT TIMING TESTING**: Use Playwright to measure event delivery timing from server to client
  * **⏱️ PLAYWRIGHT LATENCY VERIFICATION**: Use Playwright to verify events arrive within acceptable time limits (<100ms)
  * **📊 PLAYWRIGHT PERFORMANCE**: Use Playwright to test event delivery under load
  * **🚨 CRITICAL**: Test FAILS if event delivery is too slow or unreliable

- TEST-068: **SocketIO Debugging and Monitoring**
  * **🎭 PLAYWRIGHT DEBUG TESTING**: Use Playwright to enable SocketIO debugging and monitor event flow
  * **📝 PLAYWRIGHT EVENT LOGGING**: Use Playwright to verify comprehensive event logging for debugging
  * **🔍 PLAYWRIGHT TROUBLESHOOTING**: Use Playwright to test diagnostic capabilities for event issues
  * **🚨 CRITICAL**: Test FAILS if debugging tools don't provide adequate event flow visibility

**Gate Criteria**: All 8 tests (061-068) must pass before Phase 7
  * **🚨 STRICT TIMING**: Test FAILS if heartbeat rate is not 1Hz (±0.1 second tolerance)
  * **📋 REAL DATA ONLY**: No mock heartbeats - must use actual MAVLink HEARTBEAT messages via Playwright UI validation
- TEST-014: Telemetry data flow validation
- TEST-015: HUD data display validation
- TEST-015a: **GPS VALIDATION**
  * **🎭 PLAYWRIGHT BROWSER TESTING**: Use Playwright MCP to connect to drone and observe GPS data in browser
  * **📍 REAL COORDINATES**: Use Playwright selectors to verify GPS coordinates are NOT (0,0) or placeholder values
  * **📊 PLAYWRIGHT TELEMETRY PANEL**: Use Playwright to confirm actual latitude/longitude display in telemetry panel
  * **🗺️ PLAYWRIGHT MAP POSITION**: Use Playwright to verify same GPS coordinates position drone marker on map
  * **🔄 AUTOMATED DATA FLOW**: Use Playwright to test complete flow: Drone → MAVLink → Backend → UI → Display
  * **🚨 REAL GPS ONLY**: Must use actual GLOBAL_POSITION_INT messages from drone validated via Playwright UI
  * **❌ NO MOCK DATA**: Playwright test FAILS if coordinates are fake, default, or placeholder
- TEST-016: **REAL MAP TILES VALIDATION**
  * **🎭 PLAYWRIGHT BROWSER TESTING**: Use Playwright MCP to open website and observe map in browser interface
  * **🗺️ PLAYWRIGHT NO PLACEHOLDERS**: Use Playwright selectors to verify map shows real OpenStreetMap tiles with streets, buildings, labels
  * **❌ PLAYWRIGHT BLACK MAP PROHIBITION**: Playwright test FAILS if map shows black/blank background
  * **🚨 STRICT REQUIREMENT**: Use Playwright to verify Leaflet with real OSM tile servers
  * **📍 PLAYWRIGHT STREET VISIBILITY**: Use Playwright to zoom in and verify actual street names and geographic features visible
  * **💾 PLAYWRIGHT OFFLINE CAPABILITY**: Use Playwright to test map tiles load and cache for offline use

**Flight Control Tests:**
- TEST-017: ARM command real validation
- TEST-018: DISARM command real validation
- TEST-019: TAKEOFF command real validation
- TEST-020: LAND button emergency capability
- TEST-021: RTL (Return to Launch) button
- TEST-022: Flight mode buttons comprehensive

**Navigation Tests:**
- TEST-023: GO TO command real validation
- TEST-024: Navigation CLEAR real validation
- TEST-025: Navigation integration

**Mission/Fence Tests:**
- TEST-026: Geofence REQUEST button
- TEST-027: Mission REQUEST button

**Map Interface Tests:**
- TEST-028: **LAYOUT POSITION VALIDATION**
  * **🎭 PLAYWRIGHT BROWSER TESTING**: Use Playwright MCP to open website and measure component positions
  * **📏 PLAYWRIGHT HUD POSITION**: Use Playwright selectors to verify VFR HUD is in top-left quarter (25% of screen)
  * **📏 PLAYWRIGHT MAP POSITION**: Use Playwright selectors to verify map takes right half of screen (50% of screen)
  * **📏 PLAYWRIGHT CONTROLS POSITION**: Use Playwright selectors to verify controls are below HUD in bottom-left area
  * **🚨 STRICT MEASUREMENT**: Playwright test FAILS if layout deviates from specified positions
- TEST-029: **REAL MAP IMPLEMENTATION**
  * **🎭 PLAYWRIGHT BROWSER TESTING**: Use Playwright MCP to reload website and observe map area
  * **🗺️ PLAYWRIGHT OPENSTREETMAP**: Use Playwright to verify Leaflet map loads real OSM tiles with streets/buildings
  * **❌ PLAYWRIGHT NO BLACK MAP**: Playwright test FAILS if map shows black/empty background
  * **🔍 PLAYWRIGHT ZOOM FUNCTIONALITY**: Use Playwright to test map zoom shows increasing detail levels
  * **📍 PLAYWRIGHT TILE VALIDATION**: Use Playwright to verify map tiles show actual geographic features
- TEST-030: **DRONE POSITION MAP DISPLAY**
  * **🎭 PLAYWRIGHT BROWSER TESTING**: Use Playwright MCP to connect to drone and observe map
  * **📍 PLAYWRIGHT DRONE MARKER**: Use Playwright selectors to verify blue drone marker appears at correct GPS coordinates
  * **🔄 PLAYWRIGHT POSITION UPDATES**: Use Playwright to watch drone marker move as GPS position changes
  * **❌ PLAYWRIGHT NO PAGE REFRESH**: Use Playwright to verify map updates WITHOUT full webpage reload
  * **⚡ PLAYWRIGHT PARTIAL UPDATES**: Use Playwright to verify only drone marker position changes, not entire map
  * **🚨 REAL GPS DATA**: Must use actual GLOBAL_POSITION_INT messages from drone validated via Playwright

**Additional Integration Tests:**
- TEST-031: Button functionality
- TEST-032: Real drone button integration
- TEST-033: Flight control buttons comprehensive
- TEST-034: Connection workflow end-to-end

**Gate Criteria**: All 22 tests must pass before Phase 5

#### Phase 5: VFR HUD/PFD Display Testing (Tests 035-040)
**Visual component validation and Primary Flight Display**

**🚨 MANDATORY: PLAYWRIGHT MCP VISUAL VALIDATION**
- **WEBSITE MUST BE RUNNING**: Deployed and accessible via Playwright MCP browser automation
- **PLAYWRIGHT-BASED TESTING**: Use Playwright MCP to view actual PFD canvas rendering in web browser
- **AUTOMATED VISUAL CONFIRMATION**: Use Playwright selectors to verify all 15 VFR HUD components display correctly in UI
- **PLAYWRIGHT REAL-TIME OBSERVATION**: Use Playwright automation to watch telemetry updates animate in browser interface
- TEST-035: PFD canvas foundation
  * Verify 800x600 canvas rendering
  * Test coordinate system and graphics pipeline
  * Validate basic drawing operations
- TEST-036: Rectangular attitude display
  * Test artificial horizon (rectangular display)
  * Verify pitch ladder and roll indication
  * Test aircraft symbol positioning
- TEST-037: Flight data tapes
  * Verify airspeed tape (left side)
  * Test altitude tape (right side)
  * Validate current value highlighting
- TEST-038: Navigation elements
  * Test heading compass tape
  * Verify GPS status and satellite count
  * Test waypoint distance display
- TEST-039: System status displays
  * Verify battery status with color coding
  * Test armed/disarmed status overlay
  * Validate flight mode and telemetry link quality
- TEST-040: Complete VFR integration
  * All 15 HUD elements integrated
  * Real-time updates at 10Hz
  * Professional glass cockpit styling

**Gate Criteria**: All 6 tests must pass before Phase 6

#### Phase 6: UI Validation & Safety (Tests 041-045)
**Input validation, error handling, and safety confirmations**

**🚨 CRITICAL: PLAYWRIGHT MCP UI INTERACTION TESTING REQUIRED**
- **PLAYWRIGHT INTERFACE TESTING**: Use Playwright MCP to open website and interact with actual form inputs and buttons
- **PLAYWRIGHT SAFETY DIALOG TESTING**: Use Playwright to click ARM/DISARM/TAKEOFF buttons and verify confirmation dialogs appear
- **PLAYWRIGHT INPUT VALIDATION**: Use Playwright to enter invalid data in forms and observe error messages in browser
- **PLAYWRIGHT USER EXPERIENCE**: Use Playwright MCP to test exactly what users see and experience on the website
- TEST-041: UI validation comprehensive
  * Test all input field validations
  * Verify error message display
  * Test form validation before submission
- TEST-042: Validation logic
  * Test coordinate validation (-90 to 90 lat, -180 to 180 lon)
  * Verify altitude input validation
  * Test input sanitization and formatting
- TEST-043: Safety confirmations
  * Test safety dialogs for ARM/DISARM/TAKEOFF
  * Verify confirmation prevents accidental commands
  * Test emergency command overrides
- TEST-044: Critical validation
  * Test timeout handling for commands
  * Verify connection loss detection
  * Test fail-safe behaviors
- TEST-045: Final validation report
  * Comprehensive system validation
  * Generate validation report
  * Performance benchmark validation

**Gate Criteria**: All 5 tests must pass before Phase 7

#### Phase 7: Integration Testing (Tests 046-052)
**End-to-end system validation and performance testing**

**🚨 FINAL VALIDATION: COMPLETE PLAYWRIGHT MCP WEBSITE FUNCTIONALITY**
- **PLAYWRIGHT FULL WEBSITE TESTING**: Complete end-to-end user workflows through Playwright MCP browser automation
- **PLAYWRIGHT PRODUCTION SIMULATION**: Use Playwright MCP to test website as if real users are operating drone controls
- **PLAYWRIGHT COMPREHENSIVE UI VALIDATION**: Use Playwright to verify all buttons, displays, and interactions working in browser
- **PLAYWRIGHT PERFORMANCE VERIFICATION**: Use Playwright automation to observe real-time updates and responsiveness in web interface
- TEST-046: SocketIO connection
  * Complete SocketIO communication test
  * Test connection stability under load
  * Verify event handling reliability
- TEST-047: Minimal SocketIO
  * Minimal viable SocketIO functionality
  * Basic event emission and reception
  * Connection lifecycle management
- TEST-048: Navigation with connection
  * Navigation functionality with live connection
  * End-to-end waypoint navigation
  * Real-time position updates
- TEST-049: Performance integration
  * System performance under full load
  * All requirements validation simultaneously
  * Stress testing with multiple operations
- TEST-050: Safety integration
  * Complete safety system validation
  * Emergency scenarios and recovery
  * Multi-component safety coordination
- TEST-051: Full system validation
  * Complete end-to-end system test
  * All components working together
  * Production readiness validation
- TEST-052: **FINAL COMPLETE WEBSITE VALIDATION**
  * **🎭 PLAYWRIGHT LAUNCH WEBSITE**: Use Playwright MCP to deploy and access website in browser
  * **🔌 PLAYWRIGHT CONNECT VIA UI**: Use Playwright to click Connect button, enter drone IP/port in web interface
  * **👀 PLAYWRIGHT OBSERVE CONNECTION**: Use Playwright selectors to watch connection status change to "Connected" in UI
  * **🗺️ PLAYWRIGHT OBSERVE DRONE LOCATION**: Use Playwright to see blue drone marker appear on map in website
  * **📊 PLAYWRIGHT OBSERVE TELEMETRY**: Use Playwright to watch VFR HUD display real attitude, speed, altitude, battery data
  * **🚁 PLAYWRIGHT ARM SEQUENCE**: Use Playwright to click ARM button, confirm safety dialog, see "ARMED" status in UI
  * **🛫 PLAYWRIGHT TAKEOFF SEQUENCE**: Use Playwright to click TAKEOFF button, set altitude, confirm in UI
  * **✈️ PLAYWRIGHT VERIFY TAKEOFF**: Use Playwright to watch altitude increase on VFR HUD and drone position change on map
  * **🚨 CRITICAL**: ALL verification via Playwright automation in website UI - NO backend code inspection allowed
  * **🎯 SUCCESS CRITERIA**: Complete drone control workflow automated and verified through Playwright MCP browser interface

**Gate Criteria**: All 7 tests must pass for project completion

### Test Execution Strategy
**🎭 MANDATORY: PLAYWRIGHT MCP WEBSITE AUTOMATION ONLY**
- **DEPLOY WEBSITE FIRST**: Ensure website is deployed and accessible via Playwright MCP browser automation
- **PLAYWRIGHT MCP INTERACTION**: Use Playwright MCP exclusively to interact with actual website UI
- **AUTOMATED VISUAL VERIFICATION**: Use Playwright selectors to observe all changes, animations, and data updates in browser
- **PLAYWRIGHT CLICK AUTOMATION**: Use Playwright automation for button clicks, form submissions, and user interactions
- **PLAYWRIGHT END-TO-END WORKFLOWS**: Complete automated user journeys from connection to flight commands via Playwright MCP
- **NO BACKEND-ONLY TESTS**: Do not test server functions without Playwright UI interaction
- **PHASE PROGRESSION**: All tests in a phase must pass before advancing to next phase

## Development Guidelines

### Code Quality Standards
- **Type Hints**: Use Python type hints throughout
- **Documentation**: Docstrings for all public functions and classes
- **Error Handling**: Comprehensive exception handling
- **Logging**: Structured logging with appropriate levels
- **Testing**: Test-driven development approach

### Safety-Critical Development
1. **Write Test First**: Create failing test before implementation
2. **Implement Minimal Code**: Just enough to make test pass
3. **Refactor**: Improve code while maintaining green tests
4. **Never Skip Tests**: No partial implementations allowed
5. **Real Hardware Testing**: Always test with actual drone connection

### Performance Optimization
- Asynchronous operations for non-blocking UI
- Efficient canvas rendering with minimal redraws
- WebSocket connection optimization
- Memory management for long-running operations
- Caching strategies for map tiles and static data

## Deployment Requirements

### Development Environment
- Development server with debug mode enabled
- Website deployed and accessible in browser
- Auto-reload functionality for rapid development
- Virtual drone connection for testing

### Production Environment
- Production-optimized configuration
- Real drone IP and standard MAVLink port settings
- WSGI server deployment with proper worker configuration
- Enhanced error handling and logging

### System Requirements
- **Python**: 3.8+ with asyncio support
- **Memory**: 512MB minimum, 1GB recommended
- **Network**: TCP connectivity to drone
- **Browser**: Modern browser with WebSocket support

## Success Criteria

**Project completion requires ALL of:**
1. ✅ ALL 51+ tests PASS (100% pass rate required)
2. ✅ Every button functional (no mock implementations)
3. ✅ Real drone connection verified
4. ✅ Performance requirements met (<1ms log, <100ms telemetry, 10Hz updates)
5. ✅ Safety confirmations implemented and tested
6. ✅ VFR HUD displays all 15 components correctly
7. ✅ Modular architecture enforced (no file >200 lines)
8. ✅ Website fully functional and accessible in browser
9. ✅ Interactive map with click-to-fly working
10. ✅ Professional glass cockpit styling implemented
11. ✅ **Bootstrap 5 responsive design fully implemented with local assets**
12. ✅ **Complete offline functionality** (Bootstrap assets, map tiles, no CDN dependencies)
13. ✅ Offline map functionality operational

## Implementation Priority

### Phase 1: Foundation (Week 1)
1. Project structure setup
2. MAVLink connection implementation
3. Basic Flask-SocketIO application
4. Phase 1 tests (001-003)

### Phase 2: Web Interface (Week 2)
1. Download and integrate Bootstrap 5 assets locally (CSS, JS files)
2. Deploy website with local Bootstrap 5 framework
3. SocketIO real-time communication
4. Bootstrap UI components (cards, forms, buttons, alerts) using local assets
5. Responsive grid layout for different screen sizes
6. Verify offline functionality without internet access
7. Phase 2 tests (004-007)

### Phase 3: Core Functionality (Week 3)
1. Flight control implementation
2. Navigation system
3. Performance optimization
4. Phase 3-4 tests (008-033)

### Phase 4: Display & Safety (Week 4)
1. VFR HUD implementation (all 15 components)
2. Interactive map integration with Bootstrap styling
3. Bootstrap modal dialogs for safety confirmations
4. Responsive design optimization
5. Phase 5 tests (043-054) - Map and HUD layout validation

### Phase 5: Event System & Integration (Week 5)
1. SocketIO event flow validation and debugging
2. Phase 6 tests (061-068) - SocketIO event debugging
3. End-to-end integration testing
4. Performance tuning and optimization

### Phase 6: Final Polish (Week 6)
1. Cross-browser compatibility testing
2. Error handling refinement
3. Final validation and deployment preparation
4. Documentation and deployment guides

---

## Quick Start Guide

1. **Setup Environment**: Install Python dependencies including Flask, Flask-SocketIO, PyMAVLink, and testing frameworks
2. **Download Bootstrap Assets**: Download Bootstrap 5 CSS and JS files, store locally in project
3. **Configuration**: Set up environment variables for drone connection, web server, and feature toggles
4. **Run Application**: Deploy the web application and ensure browser accessibility
5. **Verify Offline Mode**: Test website functionality without internet connection
6. **Connect to Drone**: Use connection panel to establish MAVLink communication
7. **Verify Functionality**: Test heartbeat reception, telemetry display, and control responsiveness
8. **Run Tests**: Execute comprehensive test suite to validate all functionality

This comprehensive PRD provides everything needed to implement the complete WebGCS system without requiring the multi-agent Claude Code setup. The system maintains all safety-critical requirements, performance specifications, and comprehensive testing while being suitable for standard development environments like Replit.