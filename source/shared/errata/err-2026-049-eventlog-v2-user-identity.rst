:orphan:

.. only:: (mwagent or eventreporter or rsyslog) and errata_preview

   .. _err-2026-049-eventlog-v2-user-identity:

   ERR-2026-049: Windows event monitoring may omit user identity from structured properties
   ========================================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   The Event Log Monitor V2 leaves the user and user SID properties empty for
   events that contain a security user identity, although the original event
   XML contains it.

   Affected products
   -----------------

   The following released service builds are confirmed affected:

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

   Rules or output templates using structured user identity can omit
   attribution present in the original Windows event.

   How to determine whether you are affected
   -----------------------------------------

   You are affected if you use the Event Log Monitor V2 and rules or outputs
   rely on the user or user SID properties.

   Workarounds
   -----------

   Retain and consult the original event XML for identity-sensitive analysis
   until a corrected build is available.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
