:orphan:

.. only:: (winsyslog or winsyslog_j or mwagent) and errata_preview

   .. _err-2026-027-postprocess-wildcard-delay:

   ERR-2026-027: Some wildcard post-processing templates can delay message collection
   ==================================================================================

   **Status:** Scheduled

   **Publication:** Draft prepared for review

   **First published:** Pending publication

   Description
   -----------

   Post-processing templates that contain several variable-length wildcards
   evaluate non-matching messages with excessive repeated work. Short messages
   can occupy a processing worker for seconds.

   Affected products
   -----------------

   The following released service builds are confirmed affected:

   - **WinSyslog:** ``26.11.0.778``, ``26.12.0.779``, and ``26.12.1.780``
   - **MonitorWare** **Agent:** ``26.11.0.693``, ``26.12.0.694``, and
     ``26.12.1.695``

   These are the affected releases confirmed so far. They do not establish the
   earliest affected release, and other versions may also be affected. Only
   configurations that use the feature described above are affected.

   Impact
   ------

   Messages processed by templates containing several wildcards can consume
   disproportionate processing time and delay other messages.

   How to determine whether you are affected
   -----------------------------------------

   Review your Post-Process templates for rules that combine several
   variable-length wildcard elements.

   Workarounds
   -----------

   Avoid templates containing multiple variable-length wildcards or disable the
   affected post-processing action until an updated build is available.

   Resolution status
   -----------------

   The correction is scheduled for version 27.01. Exact service build numbers
   will be added when the release is published.

   Revision history
   ----------------

   - **December 14, 2026:** Draft prepared for review; not published.
