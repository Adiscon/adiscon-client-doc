:orphan:

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter or rsyslog) and errata_preview

   .. _err-2026-021-metrics-request-resources:

   ERR-2026-021: Authenticated metrics requests can exhaust service resources
   ==========================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   When the optional metrics HTTP endpoint is enabled with Windows
   authentication, certain authenticated requests that the endpoint does not
   answer with metrics data leave service resources allocated. Repeated
   requests of this kind accumulate those resources, even when the requesting
   user is not permitted to read metrics.

   Affected products
   -----------------

   The following released service builds are confirmed affected:

   - **WinSyslog:** ``26.11.0.778``, ``26.12.0.779``, and ``26.12.1.780``
   - **MonitorWare** **Agent:** ``26.11.0.693``, ``26.12.0.694``, and
     ``26.12.1.695``
   - **EventReporter:** ``26.11.0.613``, ``26.12.0.614``, and ``26.12.1.615``
   - **rsyslog Windows Agent:** ``26.11.0.357``, ``26.12.0.358``, and
     ``26.12.1.359``

   These are the affected releases confirmed so far. They do not establish the
   earliest affected release, and other versions may also be affected. Only
   configurations that use the feature described above are affected.

   Impact
   ------

   A Windows-authenticated user who can reach the endpoint may consume service
   resources through repeated requests, potentially disrupting log collection.

   How to determine whether you are affected
   -----------------------------------------

   You are affected only if the metrics HTTP endpoint is enabled. The endpoint
   is disabled by default and bound to the local computer unless configured
   otherwise.

   Workarounds
   -----------

   Disable the metrics HTTP endpoint until an updated build is available, or
   restrict endpoint reachability to trusted users and hosts. Retain Windows
   authentication and existing transport protections.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
