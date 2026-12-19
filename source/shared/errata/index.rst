:orphan:

.. _known-issues-and-errata:

.. only:: winsyslog or winsyslog_j or mwagent or eventreporter or rsyslog

   Known issues and errata
   =======================

   This section documents confirmed product behavior that can affect operation
   or the interpretation of collected data. Each notice identifies the
   affected products and service versions, the practical impact, available
   workarounds, and the planned or released correction.

   Current errata
   --------------

.. only:: eventreporter

   * `ERR-2026-002: EventReporter update reports success but program files are
     not upgraded correctly
     <err-2026-002-cross-generation-installer-upgrade.html>`__

.. only:: winsyslog or winsyslog_j or mwagent

   * `ERR-2026-001: Incorrect source address for received SNMP traps
     <err-2026-001-snmp-trap-source-address.html>`_

.. only:: winsyslog or winsyslog_j

   * `ERR-2026-002: WinSyslog update reports success but program files are not
     upgraded correctly
     <err-2026-002-winsyslog-cross-generation-installer-upgrade.html>`__

.. only:: mwagent

   * `ERR-2026-002: MonitorWare Agent update reports success but program files
     are not upgraded correctly
     <err-2026-002-mwagent-cross-generation-installer-upgrade.html>`__

.. only:: rsyslog

   * `ERR-2026-002: rsyslog Windows Agent update reports success but program
     files are not upgraded correctly
     <err-2026-002-rsyslogwa-cross-generation-installer-upgrade.html>`__

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter or rsyslog) and errata_preview

   * `ERR-2026-003: TLS forwarding can stall when a receiver stops reading
     <err-2026-003-tls-forwarding-stall.html>`__

.. only:: (mwagent or eventreporter or rsyslog) and errata_preview

   * `ERR-2026-004: The first event after a subscription restart can be skipped
     <err-2026-004-eventlog-resume-first-event.html>`__

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter or rsyslog) and errata_preview

   * `ERR-2026-005: File Action rotation can remain pending after service startup
     <err-2026-005-file-rotation-startup-pending.html>`__

.. only:: eventreporter and errata_preview

   * `ERR-2026-006: EventReporter may not find the default license file
     <err-2026-006-eventreporter-default-license.html>`__

.. only:: (winsyslog or winsyslog_j or mwagent or rsyslog) and errata_preview

   * `ERR-2026-020: A service may not find its default license file
     <err-2026-020-product-default-license.html>`__

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter or rsyslog) and errata_preview

   * `ERR-2026-021: Authenticated metrics requests can exhaust service
     resources
     <err-2026-021-metrics-request-resources.html>`__

.. only:: (winsyslog or winsyslog_j or mwagent) and errata_preview

   * `ERR-2026-022: Post-processing may interrupt message processing when
     replacing the message before later rules
     <err-2026-022-postprocess-message-replacement.html>`__

.. only:: (winsyslog or winsyslog_j or mwagent or rsyslog) and errata_preview

   * `ERR-2026-023: Normalize Event may interrupt message processing for
     certain JSON arrays
     <err-2026-023-normalize-event-json-null.html>`__

.. only:: (mwagent or rsyslog) and errata_preview

   * `ERR-2026-024: W3C log monitoring may stop when processing malformed field
     names
     <err-2026-024-w3c-long-field-names.html>`__

.. only:: (mwagent or eventreporter or rsyslog) and errata_preview

   * `ERR-2026-025: Legacy Event Log Monitor may report incorrect binary data
     or interrupt collection
     <err-2026-025-eventlog-v1-binary-data.html>`__

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter or rsyslog) and errata_preview

   * `ERR-2026-026: Compute Status Variable may stall message processing after
     rejected input
     <err-2026-026-compute-status-variable-stall.html>`__

.. only:: (winsyslog or winsyslog_j or mwagent) and errata_preview

   * `ERR-2026-027: Some wildcard post-processing templates can delay message
     collection
     <err-2026-027-postprocess-wildcard-delay.html>`__

.. only:: (mwagent or eventreporter or rsyslog) and errata_preview

   * `ERR-2026-028: Legacy event backup-file processing may interrupt
     collection on damaged files
     <err-2026-028-eventlog-v1-damaged-backup-files.html>`__

.. only:: (mwagent) and errata_preview

   * `ERR-2026-029: Database Monitor CSV processing may interrupt monitoring
     <err-2026-029-database-monitor-csv.html>`__

.. only:: (mwagent) and errata_preview

   * `ERR-2026-030: SNMP polling errors may expose unintended data in
     monitoring events
     <err-2026-030-snmp-monitor-error-data.html>`__

.. only:: (mwagent) and errata_preview

   * `ERR-2026-031: Database Monitor property output may include unintended
     data
     <err-2026-031-database-monitor-partial-text.html>`__

.. only:: (winsyslog or winsyslog_j or mwagent or rsyslog) and errata_preview

   * `ERR-2026-032: Normalized event properties may prevent cached events from
     being replayed
     <err-2026-032-cached-event-property-names.html>`__

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter or rsyslog) and errata_preview

   * `ERR-2026-033: Events with only standard properties may interrupt
     structured output
     <err-2026-033-standard-only-structured-output.html>`__

.. only:: (mwagent or rsyslog) and errata_preview

   * `ERR-2026-034: W3C field names may alter structured event output
     <err-2026-034-json-property-names.html>`__

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter) and errata_preview

   * `ERR-2026-035: Certain event text may truncate mail notifications
     <err-2026-035-mail-body-leading-period.html>`__

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter) and errata_preview

   * `ERR-2026-036: Event content can alter outgoing email notification headers
     <err-2026-036-mail-subject-line-breaks.html>`__

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter) and errata_preview

   * `ERR-2026-037: Event values may alter REST request headers
     <err-2026-037-rest-output-header-values.html>`__

.. only:: (winsyslog or winsyslog_j or mwagent) and errata_preview

   * `ERR-2026-038: Large events can delay SETP event processing
     <err-2026-038-setp-many-fields.html>`__

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter or rsyslog) and errata_preview

   * `ERR-2026-039: Out-of-range event dates may interrupt timestamp processing
     <err-2026-039-out-of-range-event-dates.html>`__

.. only:: (mwagent or eventreporter or rsyslog) and errata_preview

   * `ERR-2026-040: Directory-class conversion can disrupt legacy event
     processing
     <err-2026-040-eventlog-v1-directory-class-conversion.html>`__

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter or rsyslog) and errata_preview

   * `ERR-2026-041: Certain regex rule searches can delay event processing
     <err-2026-041-regex-filter-processing-time.html>`__

.. only:: (mwagent or eventreporter or rsyslog) and errata_preview

   * `ERR-2026-042: Concurrent directory-name conversion may interrupt classic
     Event Log processing
     <err-2026-042-eventlog-v1-concurrent-name-conversion.html>`__

.. only:: (mwagent or eventreporter or rsyslog) and errata_preview

   * `ERR-2026-043: Malformed account identifiers may increase memory use
     during classic Event Log processing
     <err-2026-043-eventlog-v1-malformed-account-ids.html>`__

.. only:: (mwagent or eventreporter or rsyslog) and errata_preview

   * `ERR-2026-044: SID conversion during repeated event-message lookup may
     interrupt monitoring
     <err-2026-044-eventlog-v1-sid-message-lookup.html>`__

.. only:: (mwagent or eventreporter) and errata_preview

   * `ERR-2026-045: Unexpected headers in templated HTTP requests
     <err-2026-045-http-request-referer.html>`__

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter) and errata_preview

   * `ERR-2026-046: Oversized HTTP responses may delay REST processing
     <err-2026-046-rest-oversized-responses.html>`__

.. only:: (mwagent) and errata_preview

   * `ERR-2026-047: Malformed monitoring replies can prevent later targets from
     being checked
     <err-2026-047-echo-request-malformed-reply.html>`__

.. only:: (mwagent or eventreporter or rsyslog) and errata_preview

   * `ERR-2026-048: Event parameter cleanup may misassign later values
     <err-2026-048-eventlog-v1-parameter-cleanup.html>`__

.. only:: (mwagent or eventreporter or rsyslog) and errata_preview

   * `ERR-2026-049: Windows event monitoring may omit user identity from
     structured properties
     <err-2026-049-eventlog-v2-user-identity.html>`__

.. only:: (winsyslog or winsyslog_j or mwagent or eventreporter) and errata_preview

   * `ERR-2026-050: Failed email transmissions can increase service memory use
     <err-2026-050-mail-send-failure-memory.html>`__

.. only:: (mwagent or rsyslog) and errata_preview

   * `ERR-2026-051: W3C log monitoring may stop when log metadata lines repeat
     <err-2026-051-w3c-repeated-metadata.html>`__

.. only:: (mwagent or rsyslog) and errata_preview

   * `ERR-2026-052: File Monitor may skip records when regular-expression
     message separators are used
     <err-2026-052-filemonitor-regex-separator-checkpoint.html>`__

.. only:: (mwagent or rsyslog) and errata_preview

   * `ERR-2026-053: File Monitor may skip records of a batch that failed
     processing
     <err-2026-053-filemonitor-failed-batch-records.html>`__

.. only:: (mwagent or rsyslog) and errata_preview

   * `ERR-2026-054: Certain regular-expression message separators may delay
     File Monitor collection
     <err-2026-054-filemonitor-regex-separator-delay.html>`__
