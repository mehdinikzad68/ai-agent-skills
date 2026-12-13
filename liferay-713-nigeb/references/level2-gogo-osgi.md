# Apache Felix Gogo Shell & OSGi Debugging — Liferay 7.1.3 CE GA4

> **Target Audience:** Server & CLI Administrator (DevOps, OSGi Debugging)
> **Version:** Liferay 7.1.3 CE GA4

---

## 1. Accessing the Gogo Shell

### Method 1: Control Panel (Recommended)
Navigate to **Control Panel → Configuration → Gogo Shell**.

### Method 2: Telnet (Command Line)
Enable developer mode in `portal-ext.properties`:
```properties
include-and-override=portal-developer.properties
```
Default telnet port: **11312** (or custom via):
```properties
module.framework.properties.osgi.console=11312
```
Then connect:
```bash
telnet localhost 11312
```

### Method 3: SSH
Liferay 7.1 CE includes an SSH-based Gogo shell on port **11311** (if enabled via developer mode).

---

## 2. Command Reference

### 2.1 Bundle Lifecycle Commands

| Command | Description | Example |
|---------|-------------|---------|
| `lb` | List all bundles with status | `lb` |
| `lb -s` | List bundles sorted by symbolic name | `lb -s` |
| `lb \| grep <pattern>` | Filter bundle list | `lb \| grep workflow` |
| `b <id>` | Show detailed bundle information | `b 754` |
| `headers <id>` | Show bundle headers (Import/Export-Package) | `headers 754` |
| `start <id>` | Start/activate a bundle | `start 754` |
| `stop <id>` | Stop/deactivate a bundle | `stop 754` |
| `install <url>` | Install a bundle from a file path or URL | `install file:///opt/jars/my-bundle.jar` |
| `uninstall <id>` | Remove an installed bundle | `uninstall 754` |
| `update <id>` | Update a bundle from its original location | `update 754` |

### 2.2 Declarative Services (SCR) Commands

| Command | Description | Example |
|---------|-------------|---------|
| `scr:list` | List all DS components with status | `scr:list` |
| `scr:list <bundleId>` | List components of a specific bundle | `scr:list 507` |
| `scr:info <componentId>` | Show detailed information about a component | `scr:info 1701` |
| `scr:info <componentName>` | Show info by component name | `scr:info com.liferay.journal.web.internal.portlet.JournalPortlet` |
| `ds:unsatisfied` | List all DS components with unsatisfied references | `ds:unsatisfied` |
| `ds:unsatisfied <bundleId>` | Show unsatisfied components for a bundle | `ds:unsatisfied 507` |

### 2.3 Dependency Manager (DM) Commands

| Command | Description | Example |
|---------|-------------|---------|
| `dm` | List all DM components and their dependencies | `dm` |
| `dm na` | List all "not available" (unresolved) DM components | `dm na` |
| `dm wtf` | Detailed report on missing services for DM components | `dm wtf` |

### 2.4 Diagnostic Commands

| Command | Description | Example |
|---------|-------------|---------|
| `diag <bundleId>` | Show why a bundle failed to resolve | `diag 754` |
| `inspect requirement service <bundleId>` | Show service requirements of a bundle | `inspect requirement service 754` |
| `inspect capability service <bundleId>` | Show service capabilities provided | `inspect capability service 754` |
| `system:check` | Run automatic anomaly scanner (`ds:unsatisfied` + `dm na`) | `system:check` |
| `upgrade:check` | List modules pending upgrade | `upgrade:check` |

### 2.5 Package & Service Inspection

| Command | Description | Example |
|---------|-------------|---------|
| `inspect capability package` | List exported packages | `inspect capability package` |
| `inspect requirement package` | List imported packages | `inspect requirement package` |
| `packages <bundleId>` | Show imported/exported packages of a bundle | `packages 754` |

---

### 2.6 Component Lifecycle Commands (`scr:enable` / `scr:disable`)

| Command | Description | Example |
|---------|-------------|---------|
| `scr:enable <componentId>` | Enable a disabled DS component | `scr:enable 1701` |
| `scr:enable <componentName>` | Enable by full class name | `scr:enable com.liferay.journal.web.internal.portlet.JournalPortlet` |
| `scr:disable <componentId>` | Disable a DS component (stays disabled until server restart) | `scr:disable 1701` |
| `scr:disable <componentName>` | Disable by full class name | `scr:disable com.liferay.some.internal.SomeComponent` |

> **Note:** When a component is disabled, it stays disabled even after bundle refresh. Only a full server restart re-enables it. Use with caution in production.

### 2.7 Configuration Admin Commands (`config:*`)

Liferay 7.1's Gogo shell supports Configuration Admin operations via the `cm:` command scope. Register it first:

```bash
g! addcommand cm (service (servicereference "org.osgi.service.cm.ConfigurationAdmin"))
```

| Command | Description | Example |
|---------|-------------|---------|
| `cm:listconfigurations <filter>` | List configs matching filter. Use `null` for all | `cm:listconfigurations null` |
| `cm:listconfigurations "(service.pid=com.liferay.journal.*)"` | List configs matching wildcard | `cm:listconfigurations "(service.pid=com.liferay.journal.*)"` |
| `cm:getconfiguration <pid>` | Get or create a single configuration | `cm:getconfiguration "com.liferay.some.configuration" "?"` |
| `cm:createfactoryconfiguration <factoryPid>` | Create a factory configuration | `cm:createfactoryconfiguration "com.liferay.blogs.configuration.BlogsGroupServiceConfiguration" "?"` |

**Example — Update a configuration via scripting:**
```bash
g! d = (((bundle 0) loadclass java.util.Hashtable) newInstance)
g! $d put "rootDir" "/data/new/document_library"
g! c = getconfiguration "com.liferay.some.configuration" "?"
g! $c update $d
```

> **Important:** The `"?"` bundle location argument makes the configuration visible to any bundle. Without it, the configuration is tied to the caller's bundle location.

**Source:** https://rotty3000.doublebite.com/Introspect-Configuration-Admin-from-Gogo-Shell/

### 2.8 Logging Commands (`logging:level`)

Liferay 7.1 provides `logging:level` commands to inspect and modify log levels at runtime:

| Command | Description | Example |
|---------|-------------|---------|
| `logging:level <context>` | List current levels for a logger context | `logging:level com.liferay.portal` |
| `logging:level <context> <name> <level>` | Set a logger's level | `logging:level null com.liferay.portal.service.impl.UserLocalServiceImpl DEBUG` |
| `logging:level <context> <name>` | Show a specific logger's level | `logging:level null com.liferay.portal.service.impl.UserLocalServiceImpl` |

**Context syntax:** `<Bundle-SymbolicName>`, `<Bundle-SymbolicName>|<Bundle-Version>`, or `null` (default).

**Example — Enable DEBUG for a specific service:**
```
g! logging:level null com.liferay.portal.service.impl.UserLocalServiceImpl DEBUG
```

> **Note:** There is NO `log:tail` command in Liferay's Felix Gogo shell. For real-time log monitoring, use OS-native `tail -f` on `$LIFERAY_HOME/logs/liferay.*.log`.

**Source:** https://learn.liferay.com/w/dxp/development/traditional-java-based-development/core-frameworks/logs

### 2.9 Service Inspection Commands

| Command | Description | Example |
|---------|-------------|---------|
| `services` | List all registered OSGi services | `services` |
| `services \| grep <pattern>` | Filter services by name | `services \| grep Workflow` |
| `inspect capability service <bundleId>` | List services provided by a bundle | `inspect capability service 754` |
| `inspect requirement service <bundleId>` | List services required by a bundle | `inspect requirement service 754` |

**Advanced service introspection via BundleContext scripting:**
```bash
# Find all implementations of a service interface
g! each [($.context getServiceReferences "com.liferay.portal.kernel.workflow.WorkflowDefinitionManager" null)] { ($.context service $it) class }

# Get a service reference and invoke methods
g! _sref = $.context getServiceReference "com.liferay.portal.kernel.workflow.WorkflowDefinitionManager"
g! _srv = $.context getService $_sref
g! $_srv getActiveWorkflowDefinitionCount -1
g! $.context ungetService $_sref
```

### 2.10 Dependency Manager Advanced Commands

| Command | Description | Example |
|---------|-------------|---------|
| `dm` | List all DM components with dependencies | `dm` |
| `dm compact` / `dm cp` | Compact output (shortened names) | `dm cp` |
| `dm nodeps` / `dm nd` | List components without dependencies | `dm nd` |
| `dm notavail` / `dm na` | List only unresolved (not available) components | `dm na` |
| `dm stats` / `dm st` | Display DM statistics | `dm stats` |
| `dm bundleIds <name>` | Check DM state of a specific bundle | `dm bundleIds "com.liferay.portal.workflow.kaleo.service"` |
| `dm components <regex>` | Filter by class name regex | `dm components .*ProbeImpl` |
| `dm services <filter>` | Filter by OSGi service filter | `dm services "(type=temperature)"` |

**Source:** https://felix.apache.org/documentation/subprojects/apache-felix-dependency-manager/tutorials/leveraging-the-shell.html

---

## 3. Diagnostic Workflow: Bundle Stuck in "Resolved" State

A bundle in **"Resolved"** state means its package dependencies are satisfied at the wiring level, but its **components** (DS or DM) may still have **unsatisfied service references** that prevent activation.

### Step-by-Step Troubleshooting Pattern

#### Step 1 — Identify the Problem Bundle
```
g! lb | grep <my-bundle-symbolic-name>
```
Check the status: `RESOLVED` (problem), `ACTIVE` (OK).

#### Step 2 — Check Declarative Services Components
```
g! scr:list <bundleId>
```
Look for components with state **`UNSATISFIED`** (missing service reference).

#### Step 3 — Diagnose Unsatisfied Component
```
g! scr:info <componentId>
```
In the output, look for:
```
State: unsatisfied reference
UnsatisfiedReference: <interface-name>
Target: null
(no target services)
```
This tells you **which service the component is waiting for**.

#### Step 4 — If no DS components, check Dependency Manager
```
g! dm na
```
Lists all "not available" DM components and their missing service dependencies.

#### Step 5 — Use `diag` for Package-Level Issues
```
g! diag <bundleId>
```
Sample output:
```
com.liferay.search.elasticsearch6.impl [754]
  Unresolved requirement: Import-Package: com.liferay.search.elasticsearch6.configuration; version="[1.0.0,2.0.0)"
```
This indicates the bundle requires a specific package version range that is not exported by any installed bundle.

#### Step 6 — Verify Package Wires
```
g! inspect requirement package <bundleId>
g! inspect capability package
```
Compare what the bundle **requires** vs what is **available**.

#### Step 7 — Verify Service Wires
```
g! inspect requirement service <bundleId>
g! inspect capability service
```

#### Step 8 — `system:check` (Automated Scan)
```
g! system:check
```
Runs `ds:unsatisfied` and `dm na` in one command.

---

## 4. Common Causes of "Resolved" State & Fixes

| Symptom | Common Cause | Fix |
|---------|-------------|-----|
| `Unresolved requirement: Import-Package` | Missing package export from another bundle | Install/start the bundle that exports the required package, or check version range mismatch |
| `UnsatisfiedReference: SomeService` | DS component's required service reference not available | Deploy or start the bundle that provides the service; check if the providing bundle's component is ACTIVE |
| `dm na` — missing service | Service Builder module not yet upgraded | Run `upgrade:check` and upgrade the module; verify database schema version matches `bnd.bnd` |
| `Component is unsatisfied` with `Configuration Policy: required` | Configuration Admin (.config file) missing for the component | Create the required `.config` file in `osgi/configs/` |
| Bundle stuck at RESOLVED after deployment | Compilation/version range mismatch between compile-time and runtime | Verify `bnd.bnd` version ranges (use `[1.0.0,2.0.0)` not `1.0.0` alone) |

---

## 5. Upgrade-Related Debugging

When a module's upgrade step fails or the module fails to activate:

```
g! upgrade:check
```
Lists modules with pending upgrade steps.

```
g! scr:info com.liferay.journal.internal.upgrade.JournalServiceUpgrade
```
Shows upgrade step component details including `UnsatisfiedReference`.

```
g! dm wtf
```
Reveals missing schema version registrations:
```
1 missing dependencies found.
-------------------------------------
The following service(s) are missing:
 * com.liferay.portal.kernel.model.Release
   (&(release.bundle.symbolic.name=com.liferay.journal.service)
     (release.schema.version=1.0.2)) is not found in the service registry
```

---

## 6. Unsatisfied Component Scanner (Automatic Monitoring)

### For DS Components
Enable automatic logging of unsatisfied Declarative Services components:

Create `org.apache.felix.scr.impl.config.ScrManagedService.cfg` in `$LIFERAY_HOME/osgi/configs/`:
```properties
ds.unsatisfied.timeout=5000
```

### For Service Builder (DM) Components
Create `com.liferay.portal.osgi.debug.spring.extender.internal.configuration.UnavailableComponentScannerConfiguration.cfg`:
```properties
unavailableComponentScanningInterval=5
```
This logs unresolved Service Builder components every 5 seconds.

---

## 7. OSGi Bundle States Reference

| State | Description |
|-------|-------------|
| **INSTALLED** | Bundle JAR is installed but packages not yet resolved |
| **RESOLVED** | Packages are wired but the bundle has not been started, or its service components are unsatisfied |
| **ACTIVE** | Bundle is running and all its components are satisfied (or lazily activated) |
| **STARTING** | Bundle is in the process of starting |
| **STOPPING** | Bundle is in the process of stopping |
| **UNINSTALLED** | Bundle has been removed |

---

## 8. Quick Diagnostic Cheatsheet

```bash
# Find your bundle
g! lb | grep myapp

# Check component status
g! scr:list 754
g! scr:info 1701
g! scr:enable 1701
g! scr:disable 1701

# Find all system problems at once
g! system:check
g! ds:unsatisfied
g! dm na
g! dm wtf
g! dm bundleIds "com.liferay.some.service"

# Check package-level issues
g! diag 754
g! inspect requirement package 754
g! inspect capability package

# Service inspect
g! inspect requirement service 754
g! inspect capability service 754

# Configuration Admin
g! addcommand cm (service (servicereference "org.osgi.service.cm.ConfigurationAdmin"))
g! cm:listconfigurations null
g! cm:getconfiguration "com.liferay.some.configuration" "?"

# Dynamic logging
g! logging:level null com.liferay.portal.service.impl.UserLocalServiceImpl DEBUG

# Advanced BundleContext
g! services | grep Workflow
g! each [($.context getServiceReferences "com.liferay.portal.kernel.workflow.WorkflowDefinitionManager" null)] { ($.context service $it) class }

# Upgrade status
g! upgrade:check
g! updateIndexesAll

# Package wiring details
g! packages 754
```

---

## 9. Real-World Troubleshooting Scenarios

### Scenario A: Scheduler Disabled → Workflow Proxy Chain Failure

**Symptom:** Workflow operations fail with `UnsupportedOperationException` or `WorkflowException`. Forms portlet shows error.

**Root Cause Chain:**
1. `scheduler.enabled=false` is set in `portal-ext.properties` → `TriggerFactory` service is NOT registered
2. `com.liferay.portal.workflow.kaleo.service` bundle's Spring extender waits for `TriggerFactory` in `context.dependencies`
3. All Spring-managed components (including `WorkflowDefinitionManagerImpl`) fail to register as OSGi services
4. A proxy `WorkflowDefinitionManager` is injected instead of the real implementation
5. The proxy throws `UnsupportedOperationException` on method calls

**Diagnosis:**
```
g! each [($.context getServiceReferences "com.liferay.portal.kernel.workflow.WorkflowDefinitionManager" null)] { ($.context service $it) class }
# Output: class com.sun.proxy.$Proxy... (proxy present, but real impl missing)

g! dm bundleIds "com.liferay.portal.workflow.kaleo.service"
# Check DM state — likely shows missing TriggerFactory dependency

g! dm wtf
# May show: dm.demo.Sensor is not found in the service registry
```

**Fix:** Either enable scheduler (`scheduler.enabled=true`) or make the workflow component reference optional with `(proxy.bean=false)` target filter.

---

### Scenario B: Circular Dependency Between Two DS Components

**Symptom:** Bundle shows `ACTIVE` state but `ds:unsatisfied` lists components in "unsatisfied reference" state. No bundle-level errors.

**Root Cause:**
- Component A (`@Reference` → Component B)
- Component B (`@Reference` → Component A)
- Neither activates because each is waiting for the other

**Diagnosis:**
```
g! ds:unsatisfied
g! scr:info <componentId_A>
# Shows: UnsatisfiedReference: <componentB_interface>

g! scr:info <componentId_B>
# Shows: UnsatisfiedReference: <componentA_interface>
```

**Fix:** Break the circular dependency:
1. Convert one reference to `cardinality = ReferenceCardinality.OPTIONAL`
2. Use `@Reference(policyOption = ReferencePolicyOption.GREEDY)`
3. Introduce a third intermediate component
4. Use OSGi `ServiceTracker` directly instead of `@Reference`

---

### Scenario C: Spring Extender `context.dependencies` Verification

**Symptom:** Bundle is `ACTIVE` but no service components from that bundle are registered. Service Builder modules fail to provide their services.

**Root Cause:** The bundle's `OSGI-INF/context/context.dependencies` file lists a dependency that is not available as an OSGi service. Spring extender skips ALL bean registrations when even one dependency is missing.

**Diagnosis:**
```
# Check if any services from this bundle are registered
g! services | grep <bundle-package-pattern>

# Check DM state for the bundle
g! dm bundleIds "com.liferay.some.service"

# Check if the bundle's component is missing
g! scr:list <bundleId>

# Read the context.dependencies file (extract from bundle JAR):
g! headers <bundleId>
# Look for: Spring-Context: ...context.dependencies

# If OSGI-INF/context/context.dependencies lists a missing service,
# NONE of the bundle's Spring beans will be registered
```

**Fix:**
1. Deploy the bundle that provides the missing dependency service
2. Update the dependency version range in `context.dependencies`
3. Remove the optional dependency from `context.dependencies` if it is not truly required

**Source:** https://liferay.dev/b/troubleshooting-liferay-from-source

---

## References
- Liferay Learn: Gogo Shell Commands — https://learn.liferay.com/w/dxp/development/traditional-java-based-development/fundamentals/using-the-gogo-shell/gogo-shell-commands
- Liferay Learn: Logging Configuration — https://learn.liferay.com/w/dxp/development/traditional-java-based-development/core-frameworks/logs
- Liferay Learn: Detecting Unresolved OSGi Components — https://github.com/liferay/liferay-docs/blob/master/en/developer/appdev/articles/99-troubleshooting-application-development-issues/detecting-unresolved-osgi-components.markdown
- Liferay Learn: Upgrading Modules Using Gogo Shell — https://learn.liferay.com/w/dxp/self-hosted-installation-and-upgrades/upgrading-liferay/troubleshooting-upgrades/upgrading-modules-using-gogo-shell
- Liferay Learn: Mastering Liferay OSGi Basics — Troubleshooting and Runtime Control — https://learn.liferay.com/course/using-the-gogo-shell
- Liferay Dev: Troubleshooting from Source — https://liferay.dev/b/troubleshooting-liferay-from-source
- Liferay Dev: Resolving Missing Components — https://liferay.dev/b/resolving-missing-components
- SurekhaTech: Gogo Shell in Liferay 7 and 7.1 — https://www.surekhatech.com/blog/gogo-shell-in-liferay-7-and-7-1
- LiferaySavvy: Apache Gogo Shell Commands in Liferay 7.2/DXP — https://www.liferaysavvy.com/2020/02/useful-apache-gogo-shell-commands-in.html
- Raymond Auge: Introspect Configuration Admin from Gogo Shell — https://rotty3000.doublebite.com/Introspect-Configuration-Admin-from-Gogo-Shell/
- OSGi enRoute: Gogo Shell FAQ — https://enroute.osgi.org/FAQ/500-gogo.html
- Apache Felix: Gogo Shell Documentation — https://felix.apache.org/documentation/subprojects/apache-felix-gogo.html
- Apache Felix: Declarative Services Documentation — http://felix.apache.org/documentation/subprojects/apache-felix-service-component-runtime.html
- Apache Felix: Dependency Manager Documentation — http://felix.apache.org/documentation/subprojects/apache-felix-dependency-manager.html
