# ReVeal Stage 1 Candidates — Batch 22/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_16965_12475
- **IDs**: `reveal:train:16965` -> `reveal:train:12475` | **func**: `_LMBCSGetNextUCharWorker` | **project**: `chrome` | **sim**: 0.999 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static UChar32 _LMBCSGetNextUCharWorker ( UConverterToUnicodeArgs * args , UErrorCode * err )`
- **after_sig**: `static UChar32 U_CALLCONV _LMBCSGetNextUCharWorker ( UConverterToUnicodeArgs * args , UErrorCode * err )`
```diff
--- reveal:train:16965
+++ reveal:train:12475
@@ -1,6 +1,6 @@
-static UChar32 _LMBCSGetNextUCharWorker ( UConverterToUnicodeArgs * args , UErrorCode * err ) {
+static UChar32 U_CALLCONV _LMBCSGetNextUCharWorker ( UConverterToUnicodeArgs * args , UErrorCode * err ) {
  UChar32 uniChar = 0 ;
  ulmbcs_byte_t CurByte ;
  if ( args -> source >= args -> sourceLimit ) {
  * err = U_ILLEGAL_ARGUMENT_ERROR ;
  return 0xffff ;
```

## reveal_clean_16976_6177
- **IDs**: `reveal:train:16976` -> `reveal:train:6177` | **func**: `mpeg_decode_mb` | **project**: `debian` | **sim**: 0.9984 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:16976
+++ reveal:train:6177
@@ -4,18 +4,18 @@
  av_dlog ( s -> avctx , "decode_mb: x=%d y=%d\n" , s -> mb_x , s -> mb_y ) ;
  assert ( s -> mb_skipped == 0 ) ;
  if ( s -> mb_skip_run -- != 0 ) {
  if ( s -> pict_type == AV_PICTURE_TYPE_P ) {
  s -> mb_skipped = 1 ;
- s -> current_picture . f . mb_type [ s -> mb_x + s -> mb_y * s -> mb_stride ] = MB_TYPE_SKIP | MB_TYPE_L0 | MB_TYPE_16x16 ;
+ s -> current_picture . mb_type [ s -> mb_x + s -> mb_y * s -> mb_stride ] = MB_TYPE_SKIP | MB_TYPE_L0 | MB_TYPE_16x16 ;
  }
  else {
  int mb_type ;
- if ( s -> mb_x ) mb_type = s -> current_picture . f . mb_type [ s -> mb_x + s -> mb_y * s -> mb_stride - 1 ] ;
- else mb_type = s -> current_picture . f . mb_type [ s -> mb_width + ( s -> mb_y - 1 ) * s -> mb_stride - 1 ] ;
+ if ( s -> mb_x ) mb_type = s -> current_picture . mb_type [ s -> mb_x + s -> mb_y * s -> mb_stride - 1 ] ;
+ else mb_type = s -> current_picture . mb_type [ s -> mb_width + ( s -> mb_y - 1 ) * s -> mb_stride - 1 ] ;
  if ( IS_INTRA ( mb_type ) ) return - 1 ;
- s -> current_picture . f . mb_type [ s -> mb_x + s -> mb_y * s -> mb_stride ] = mb_type | MB_TYPE_SKIP ;
+ s -> current_picture . mb_type [ s -> mb_x + s -> mb_y * s -> mb_stride ] = mb_type | MB_TYPE_SKIP ;
  if ( ( s -> mv [ 0 ] [ 0 ] [ 0 ] | s -> mv [ 0 ] [ 0 ] [ 1 ] | s -> mv [ 1 ] [ 0 ] [ 0 ] | s -> mv [ 1 ] [ 0 ] [ 1 ] ) == 0 ) s -> mb_skipped = 1 ;
  }
  return 0 ;
  }
  switch ( s -> pict_type ) {
@@ -329,8 +329,8 @@
  for ( i = 0 ;
  i < 12 ;
  i ++ ) s -> block_last_index [ i ] = - 1 ;
  }
  }
- s -> current_picture . f . mb_type [ s -> mb_x + s -> mb_y * s -> mb_stride ] = mb_type ;
+ s -> current_picture . mb_type [ s -> mb_x + s -> mb_y * s -> mb_stride ] = mb_type ;
  return 0 ;
  }
```

## reveal_clean_16985_6786
- **IDs**: `reveal:train:16985` -> `reveal:train:6786` | **func**: `proto_register_mswsp` | **project**: `debian` | **sim**: 0.9984 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:16985
+++ reveal:train:6786
@@ -886,10 +886,14 @@
  static gint * ett [ ] = {
  & ett_mswsp , & ett_mswsp_hdr , & ett_mswsp_msg , & ett_mswsp_pad , & ett_mswsp_property_restriction , & ett_CRestrictionArray , & ett_CBaseStorageVariant , & ett_CBaseStorageVariant_Vector , & ett_CBaseStorageVariant_Array , & ett_CDbColId , & ett_GUID , & ett_CDbProp , & ett_CDbPropSet , & ett_CDbPropSet_Array , & ett_CRestriction , & ett_CNodeRestriction , & ett_CPropertyRestriction , & ett_CCoercionRestriction , & ett_CContentRestriction , & ett_RANGEBOUNDARY , & ett_CRangeCategSpec , & ett_CCategSpec , & ett_CAggregSpec , & ett_CAggregSet , & ett_CCategorizationSpec , & ett_CAggregSortKey , & ett_CSortAggregSet , & ett_CInGroupSortAggregSet , & ett_CInGroupSortAggregSets , & ett_CRowsetProperties , & ett_CFullPropSpec , & ett_CPidMapper , & ett_CSort , & ett_CSortSet , & ett_CNatLanguageRestriction , & ett_CColumnGroup , & ett_CColumnGroupArray , & ett_LCID , & ett_CTableColumn , & ett_Array , & ett_SeekDescription , & ett_CRowsSeekNext , & ett_CRowsSeekAt , & ett_CRowsSeekAtRatio , & ett_CRowsSeekByBookmark , & ett_GetRowsRow , & ett_GetRowsColumn , & ett_CRowVariant , & ett_CRowVariant_Vector , & ett_mswsp_bool_options , & ett_mswsp_uin32_array , & ett_mswsp_msg_padding , & ett_mswsp_msg_creusewhere }
  ;
  static ei_register_info ei [ ] = {
  {
+ & ei_mswsp_invalid_variant_type , {
+ "mswsp.invalid_variant_type" , PI_PROTOCOL , PI_ERROR , "Invalid variant type" , EXPFILL }
+ }
+ , {
  & ei_missing_msg_context , {
  "mswsp.msg.cpmgetrows.missing_msg_context" , PI_SEQUENCE , PI_WARN , "previous messages needed for context not captured" , EXPFILL }
  }
  , {
  & ei_mswsp_msg_cpmsetbinding_ccolumns , {
```

## reveal_clean_17043_4521
- **IDs**: `reveal:train:17043` -> `reveal:train:4521` | **func**: `ossl_x509name_cmp` | **project**: `debian` | **sim**: 0.9818 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (constant_changed)
```diff
--- reveal:train:17043
+++ reveal:train:4521
@@ -1,7 +1,7 @@
 static VALUE ossl_x509name_cmp ( VALUE self , VALUE other ) {
  int result ;
  result = ossl_x509name_cmp0 ( self , other ) ;
  if ( result < 0 ) return INT2FIX ( - 1 ) ;
- if ( result > 1 ) return INT2FIX ( 1 ) ;
+ if ( result > 0 ) return INT2FIX ( 1 ) ;
  return INT2FIX ( 0 ) ;
  }
```

## reveal_clean_17123_13226
- **IDs**: `reveal:train:17123` -> `reveal:train:13226` | **func**: `tipc_nl_compat_link_dump` | **project**: `debian` | **sim**: 0.9846 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:17123
+++ reveal:train:13226
@@ -5,8 +5,8 @@
  if ( ! attrs [ TIPC_NLA_LINK ] ) return - EINVAL ;
  err = nla_parse_nested ( link , TIPC_NLA_LINK_MAX , attrs [ TIPC_NLA_LINK ] , NULL ) ;
  if ( err ) return err ;
  link_info . dest = nla_get_flag ( link [ TIPC_NLA_LINK_DEST ] ) ;
  link_info . up = htonl ( nla_get_flag ( link [ TIPC_NLA_LINK_UP ] ) ) ;
- strcpy ( link_info . str , nla_data ( link [ TIPC_NLA_LINK_NAME ] ) ) ;
+ nla_strlcpy ( link_info . str , nla_data ( link [ TIPC_NLA_LINK_NAME ] ) , TIPC_MAX_LINK_NAME ) ;
  return tipc_add_tlv ( msg -> rep , TIPC_TLV_LINK_INFO , & link_info , sizeof ( link_info ) ) ;
  }
```

## reveal_clean_17129_4851
- **IDs**: `reveal:train:17129` -> `reveal:train:4851` | **func**: `srtp_unprotect_aead` | **project**: `chrome` | **sim**: 0.9959 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:17129
+++ reveal:train:4851
@@ -18,11 +18,11 @@
  enc_start = ( uint32_t * ) hdr + uint32s_in_rtp_header + hdr -> cc ;
  if ( hdr -> x == 1 ) {
  srtp_hdr_xtnd_t * xtn_hdr = ( srtp_hdr_xtnd_t * ) enc_start ;
  enc_start += ( ntohs ( xtn_hdr -> length ) + 1 ) ;
  }
- if ( ! ( ( uint8_t * ) enc_start < ( uint8_t * ) hdr + * pkt_octet_len ) ) return err_status_parse_err ;
+ if ( ! ( ( uint8_t * ) enc_start < ( uint8_t * ) hdr + ( * pkt_octet_len - tag_len ) ) ) return err_status_parse_err ;
  enc_octet_len = ( unsigned int ) ( * pkt_octet_len - ( ( uint8_t * ) enc_start - ( uint8_t * ) hdr ) ) ;
  if ( enc_octet_len < ( unsigned int ) tag_len ) {
  return err_status_cipher_fail ;
  }
  switch ( key_limit_update ( stream -> limit ) ) {
```

## reveal_clean_17131_12319
- **IDs**: `reveal:train:17131` -> `reveal:train:12319` | **func**: `compareMappingsUnicodeFirst` | **project**: `chrome` | **sim**: 0.9907 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static int32_t compareMappingsUnicodeFirst ( const void * context , const void * left , const void * right )`
- **after_sig**: `static int32_t U_CALLCONV compareMappingsUnicodeFirst ( const void * context , const void * left , const void * right )`
```diff
--- reveal:train:17131
+++ reveal:train:12319
@@ -1,3 +1,3 @@
-static int32_t compareMappingsUnicodeFirst ( const void * context , const void * left , const void * right ) {
+static int32_t U_CALLCONV compareMappingsUnicodeFirst ( const void * context , const void * left , const void * right ) {
  return compareMappings ( ( UCMTable * ) context , ( const UCMapping * ) left , ( UCMTable * ) context , ( const UCMapping * ) right , TRUE ) ;
  }
```

## reveal_clean_17151_12801
- **IDs**: `reveal:train:17151` -> `reveal:train:12801` | **func**: `sdp_parse_fmtp_config_h264` | **project**: `debian` | **sim**: 0.9887 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:17151
+++ reveal:train:12801
@@ -8,11 +8,11 @@
  else if ( ! strcmp ( attr , "profile-level-id" ) ) {
  if ( strlen ( value ) == 6 ) parse_profile_level_id ( s , h264_data , value ) ;
  }
  else if ( ! strcmp ( attr , "sprop-parameter-sets" ) ) {
  int ret ;
- if ( value [ strlen ( value ) - 1 ] == ',' ) {
+ if ( * value == 0 || value [ strlen ( value ) - 1 ] == ',' ) {
  av_log ( s , AV_LOG_WARNING , "Missing PPS in sprop-parameter-sets, ignoring\n" ) ;
  return 0 ;
  }
  par -> extradata_size = 0 ;
  av_freep ( & par -> extradata ) ;
```

## reveal_clean_17186_6288
- **IDs**: `reveal:train:17186` -> `reveal:train:6288` | **func**: `vp9_iwht4x4_16_add_c` | **project**: `chrome` | **sim**: 0.9857 | **n_edits**: 5 | **sig_changed**: True | **old_acc**: False (rename)
- **before_sig**: `void vp9_iwht4x4_16_add_c ( const int16_t * input , uint8_t * dest , int stride )`
- **after_sig**: `void vp9_iwht4x4_16_add_c ( const tran_low_t * input , uint8_t * dest , int stride )`
```diff
--- reveal:train:17186
+++ reveal:train:6288
@@ -1,11 +1,11 @@
-void vp9_iwht4x4_16_add_c ( const int16_t * input , uint8_t * dest , int stride ) {
+void vp9_iwht4x4_16_add_c ( const tran_low_t * input , uint8_t * dest , int stride ) {
  int i ;
- int16_t output [ 16 ] ;
- int a1 , b1 , c1 , d1 , e1 ;
- const int16_t * ip = input ;
- int16_t * op = output ;
+ tran_low_t output [ 16 ] ;
+ tran_high_t a1 , b1 , c1 , d1 , e1 ;
+ const tran_low_t * ip = input ;
+ tran_low_t * op = output ;
  for ( i = 0 ;
  i < 4 ;
  i ++ ) {
  a1 = ip [ 0 ] >> UNIT_QUANT_SHIFT ;
  c1 = ip [ 1 ] >> UNIT_QUANT_SHIFT ;
```

## reveal_clean_17206_17563
- **IDs**: `reveal:train:17206` -> `reveal:train:17563` | **func**: `cmd_hash_engine` | **project**: `debian` | **sim**: 0.9907 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:17206
+++ reveal:train:17563
@@ -7,8 +7,8 @@
  }
  else if ( strcasecmp ( p1 , "off" ) == 0 ) {
  dcfg -> hash_is_enabled = HASH_DISABLED ;
  dcfg -> hash_enforcement = HASH_DISABLED ;
  }
- else return apr_psprintf ( cmd -> pool , "ModSecurity: Invalid value for SecRuleEngine: %s" , p1 ) ;
+ else return apr_psprintf ( cmd -> pool , "ModSecurity: Invalid value for SexHashEngine: %s" , p1 ) ;
  return NULL ;
  }
```

## reveal_clean_17229_14274
- **IDs**: `reveal:train:17229` -> `reveal:train:14274` | **func**: `fill_mode_info_sb` | **project**: `chrome` | **sim**: 0.9895 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:17229
+++ reveal:train:14274
@@ -4,28 +4,28 @@
  PARTITION_TYPE partition = pc_tree -> partitioning ;
  assert ( bsize >= BLOCK_8X8 ) ;
  if ( mi_row >= cm -> mi_rows || mi_col >= cm -> mi_cols ) return ;
  switch ( partition ) {
  case PARTITION_NONE : set_modeinfo_offsets ( cm , xd , mi_row , mi_col ) ;
- * ( xd -> mi [ 0 ] ) = pc_tree -> none . mic ;
+ * ( xd -> mi [ 0 ] . src_mi ) = pc_tree -> none . mic ;
  duplicate_mode_info_in_sb ( cm , xd , mi_row , mi_col , bsize ) ;
  break ;
  case PARTITION_VERT : set_modeinfo_offsets ( cm , xd , mi_row , mi_col ) ;
- * ( xd -> mi [ 0 ] ) = pc_tree -> vertical [ 0 ] . mic ;
+ * ( xd -> mi [ 0 ] . src_mi ) = pc_tree -> vertical [ 0 ] . mic ;
  duplicate_mode_info_in_sb ( cm , xd , mi_row , mi_col , bsize ) ;
  if ( mi_col + hbs < cm -> mi_cols ) {
  set_modeinfo_offsets ( cm , xd , mi_row , mi_col + hbs ) ;
- * ( xd -> mi [ 0 ] ) = pc_tree -> vertical [ 1 ] . mic ;
+ * ( xd -> mi [ 0 ] . src_mi ) = pc_tree -> vertical [ 1 ] . mic ;
  duplicate_mode_info_in_sb ( cm , xd , mi_row , mi_col + hbs , bsize ) ;
  }
  break ;
  case PARTITION_HORZ : set_modeinfo_offsets ( cm , xd , mi_row , mi_col ) ;
- * ( xd -> mi [ 0 ] ) = pc_tree -> horizontal [ 0 ] . mic ;
+ * ( xd -> mi [ 0 ] . src_mi ) = pc_tree -> horizontal [ 0 ] . mic ;
  duplicate_mode_info_in_sb ( cm , xd , mi_row , mi_col , bsize ) ;
  if ( mi_row + hbs < cm -> mi_rows ) {
  set_modeinfo_offsets ( cm , xd , mi_row + hbs , mi_col ) ;
- * ( xd -> mi [ 0 ] ) = pc_tree -> horizontal [ 1 ] . mic ;
+ * ( xd -> mi [ 0 ] . src_mi ) = pc_tree -> horizontal [ 1 ] . mic ;
  duplicate_mode_info_in_sb ( cm , xd , mi_row + hbs , mi_col , bsize ) ;
  }
  break ;
  case PARTITION_SPLIT : {
  BLOCK_SIZE subsubsize = get_subsize ( subsize , PARTITION_SPLIT ) ;
```

## reveal_clean_17256_2220
- **IDs**: `reveal:train:17256` -> `reveal:train:2220` | **func**: `parseDiagnosticInfo` | **project**: `debian` | **sim**: 0.9083 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:17256
+++ reveal:train:2220
@@ -4,11 +4,18 @@
  ;
  gint iOffset = * pOffset ;
  guint8 EncodingMask ;
  proto_tree * subtree ;
  proto_item * ti ;
+ guint opcua_nested_count ;
  subtree = proto_tree_add_subtree_format ( tree , tvb , * pOffset , - 1 , ett_opcua_diagnosticinfo , & ti , "%s: DiagnosticInfo" , szFieldName ) ;
+ opcua_nested_count = GPOINTER_TO_UINT ( p_get_proto_data ( pinfo -> pool , pinfo , proto_opcua , 0 ) ) ;
+ if ( ++ opcua_nested_count > MAX_NESTING_DEPTH ) {
+ expert_add_info ( pinfo , ti , & ei_nesting_depth ) ;
+ return ;
+ }
+ p_add_proto_data ( pinfo -> pool , pinfo , proto_opcua , 0 , GUINT_TO_POINTER ( opcua_nested_count ) ) ;
  EncodingMask = tvb_get_guint8 ( tvb , iOffset ) ;
  proto_tree_add_bitmask ( subtree , tvb , iOffset , hf_opcua_diag_mask , ett_opcua_diagnosticinfo_encodingmask , diag_mask , ENC_LITTLE_ENDIAN ) ;
  iOffset ++ ;
  if ( EncodingMask & DIAGNOSTICINFO_ENCODINGMASK_SYMBOLICID_FLAG ) {
  parseInt32 ( subtree , tvb , pinfo , & iOffset , hf_opcua_diag_symbolicid ) ;
```

## reveal_clean_17271_3377
- **IDs**: `reveal:train:17271` -> `reveal:train:3377` | **func**: `u_scanf_spellout_handler` | **project**: `chrome` | **sim**: 0.9755 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:17271
+++ reveal:train:3377
@@ -1,6 +1,8 @@
 static int32_t u_scanf_spellout_handler ( UFILE * input , u_scanf_spec_info * info , ufmt_args * args , const UChar * fmt , int32_t * fmtConsumed , int32_t * argConverted ) {
+ ( void ) fmt ;
+ ( void ) fmtConsumed ;
  int32_t len ;
  double num ;
  UNumberFormat * format ;
  int32_t parsePos = 0 ;
  int32_t skipped ;
```

## reveal_clean_17284_16058
- **IDs**: `reveal:train:17284` -> `reveal:train:16058` | **func**: `read_inter_segment_id` | **project**: `chrome` | **sim**: 0.9943 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:17284
+++ reveal:train:16058
@@ -1,8 +1,8 @@
 static int read_inter_segment_id ( VP9_COMMON * const cm , MACROBLOCKD * const xd , int mi_row , int mi_col , vp9_reader * r ) {
  struct segmentation * const seg = & cm -> seg ;
- MB_MODE_INFO * const mbmi = & xd -> mi [ 0 ] -> mbmi ;
+ MB_MODE_INFO * const mbmi = & xd -> mi [ 0 ] . src_mi -> mbmi ;
  const BLOCK_SIZE bsize = mbmi -> sb_type ;
  int predicted_segment_id , segment_id ;
  if ( ! seg -> enabled ) return 0 ;
  predicted_segment_id = vp9_get_segment_id ( cm , cm -> last_frame_seg_map , bsize , mi_row , mi_col ) ;
  if ( ! seg -> update_map ) return predicted_segment_id ;
```

## reveal_clean_17315_8122
- **IDs**: `reveal:train:17315` -> `reveal:train:8122` | **func**: `_SCSUReset` | **project**: `chrome` | **sim**: 0.9969 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _SCSUReset ( UConverter * cnv , UConverterResetChoice choice )`
- **after_sig**: `static void U_CALLCONV _SCSUReset ( UConverter * cnv , UConverterResetChoice choice )`
```diff
--- reveal:train:17315
+++ reveal:train:8122
@@ -1,6 +1,6 @@
-static void _SCSUReset ( UConverter * cnv , UConverterResetChoice choice ) {
+static void U_CALLCONV _SCSUReset ( UConverter * cnv , UConverterResetChoice choice ) {
  SCSUData * scsu = ( SCSUData * ) cnv -> extraInfo ;
  if ( choice <= UCNV_RESET_TO_UNICODE ) {
  uprv_memcpy ( scsu -> toUDynamicOffsets , initialDynamicOffsets , 32 ) ;
  scsu -> toUIsSingleByteMode = TRUE ;
  scsu -> toUState = readCommand ;
```

## reveal_clean_17321_17954
- **IDs**: `reveal:train:17321` -> `reveal:train:17954` | **func**: `dissect_h225_Progress_UUIE` | **project**: `debian` | **sim**: 0.918 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (constant_changed)
```diff
--- reveal:train:17321
+++ reveal:train:17954
@@ -2,10 +2,14 @@
   h225_packet_info * h225_pi ;
  offset = dissect_per_sequence ( tvb , offset , actx , tree , hf_index , ett_h225_Progress_UUIE , Progress_UUIE_sequence ) ;
   h225_pi = ( h225_packet_info * ) p_get_proto_data ( wmem_packet_scope ( ) , actx -> pinfo , proto_h225 , 0 ) ;
  if ( h225_pi != NULL ) {
  h225_pi -> cs_type = H225_PROGRESS ;
- if ( contains_faststart == TRUE ) g_snprintf ( h225_pi -> frame_label , 50 , "%s OLC (%s)" , val_to_str ( h225_pi -> cs_type , T_h323_message_body_vals , "<unknown>" ) , h225_pi -> frame_label ) ;
+ if ( contains_faststart ) {
+ char temp [ 50 ] ;
+ g_snprintf ( temp , 50 , "%s OLC (%s)" , val_to_str ( h225_pi -> cs_type , T_h323_message_body_vals , "<unknown>" ) , h225_pi -> frame_label ) ;
+ g_strlcpy ( h225_pi -> frame_label , temp , 50 ) ;
+ }
  else g_snprintf ( h225_pi -> frame_label , 50 , "%s" , val_to_str ( h225_pi -> cs_type , T_h323_message_body_vals , "<unknown>" ) ) ;
  }
  return offset ;
  }
```

## reveal_clean_17348_6044
- **IDs**: `reveal:train:17348` -> `reveal:train:6044` | **func**: `i_alloc_struct_array_immovable` | **project**: `debian` | **sim**: 0.8881 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:17348
+++ reveal:train:6044
@@ -1,9 +1,11 @@
 static void * i_alloc_struct_array_immovable ( gs_memory_t * mem , uint num_elements , gs_memory_type_ptr_t pstype , client_name_t cname ) {
  gs_ref_memory_t * const imem = ( gs_ref_memory_t * ) mem ;
  obj_header_t * obj ;
+ ulong lsize ;
  # ifdef MEMENTO if ( Memento_failThisEvent ( ) ) return NULL ;
  # endif ALLOC_CHECK_SIZE ( mem , pstype ) ;
- obj = alloc_obj ( imem , ( ulong ) num_elements * pstype -> ssize , pstype , ALLOC_IMMOVABLE | ALLOC_DIRECT , cname ) ;
+ if ( alloc_array_check_size ( num_elements , pstype -> ssize , & lsize ) == false ) return NULL ;
+ obj = alloc_obj ( imem , lsize , pstype , ALLOC_IMMOVABLE | ALLOC_DIRECT , cname ) ;
  if_debug7m ( 'A' , mem , "[a%d|+<.]%s %s*(%lu=%u*%u) = 0x%lx\n" , alloc_trace_space ( imem ) , client_name_string ( cname ) , struct_type_name_string ( pstype ) , ( ulong ) num_elements * pstype -> ssize , num_elements , pstype -> ssize , ( ulong ) obj ) ;
  return ( char * ) obj ;
  }
```

## reveal_clean_17425_5333
- **IDs**: `reveal:train:17425` -> `reveal:train:5333` | **func**: `ipvideo_decode_block_opcode_0x7_16` | **project**: `debian` | **sim**: 0.9914 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int ipvideo_decode_block_opcode_0x7_16 ( IpvideoContext * s )`
- **after_sig**: `static int ipvideo_decode_block_opcode_0x7_16 ( IpvideoContext * s , AVFrame * frame )`
```diff
--- reveal:train:17425
+++ reveal:train:5333
@@ -1,6 +1,6 @@
-static int ipvideo_decode_block_opcode_0x7_16 ( IpvideoContext * s ) {
+static int ipvideo_decode_block_opcode_0x7_16 ( IpvideoContext * s , AVFrame * frame ) {
  int x , y ;
  uint16_t P [ 2 ] ;
  unsigned int flags ;
  uint16_t * pixel_ptr = ( uint16_t * ) s -> pixel_ptr ;
  P [ 0 ] = bytestream2_get_le16 ( & s -> stream_ptr ) ;
```

## reveal_clean_17429_12812
- **IDs**: `reveal:train:17429` -> `reveal:train:12812` | **func**: `init_mv` | **project**: `debian` | **sim**: 0.9163 | **n_edits**: 5 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static void init_mv ( FourXContext * f )`
- **after_sig**: `static void init_mv ( FourXContext * f , int linesize )`
```diff
--- reveal:train:17429
+++ reveal:train:12812
@@ -1,9 +1,9 @@
-static void init_mv ( FourXContext * f ) {
+static void init_mv ( FourXContext * f , int linesize ) {
  int i ;
  for ( i = 0 ;
  i < 256 ;
  i ++ ) {
- if ( f -> version > 1 ) f -> mv [ i ] = mv [ i ] [ 0 ] + mv [ i ] [ 1 ] * f -> current_picture -> linesize [ 0 ] / 2 ;
- else f -> mv [ i ] = ( i & 15 ) - 8 + ( ( i >> 4 ) - 8 ) * f -> current_picture -> linesize [ 0 ] / 2 ;
+ if ( f -> version > 1 ) f -> mv [ i ] = mv [ i ] [ 0 ] + mv [ i ] [ 1 ] * linesize / 2 ;
+ else f -> mv [ i ] = ( i & 15 ) - 8 + ( ( i >> 4 ) - 8 ) * linesize / 2 ;
  }
  }
```

## reveal_clean_17475_2844
- **IDs**: `reveal:train:17475` -> `reveal:train:2844` | **func**: `hb_shape_plan_create` | **project**: `chrome` | **sim**: 0.9886 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:17475
+++ reveal:train:2844
@@ -1,11 +1,11 @@
 hb_shape_plan_t * hb_shape_plan_create ( hb_face_t * face , const hb_segment_properties_t * props , const hb_feature_t * user_features , unsigned int num_user_features , const char * const * shaper_list ) {
  DEBUG_MSG_FUNC ( SHAPE_PLAN , NULL , "face=%p num_features=%d shaper_list=%p" , face , num_user_features , shaper_list ) ;
  hb_shape_plan_t * shape_plan ;
  hb_feature_t * features = NULL ;
  if ( unlikely ( ! face ) ) face = hb_face_get_empty ( ) ;
- if ( unlikely ( ! props || hb_object_is_inert ( face ) ) ) return hb_shape_plan_get_empty ( ) ;
+ if ( unlikely ( ! props ) ) return hb_shape_plan_get_empty ( ) ;
  if ( num_user_features && ! ( features = ( hb_feature_t * ) malloc ( num_user_features * sizeof ( hb_feature_t ) ) ) ) return hb_shape_plan_get_empty ( ) ;
  if ( ! ( shape_plan = hb_object_create < hb_shape_plan_t > ( ) ) ) {
  free ( features ) ;
  return hb_shape_plan_get_empty ( ) ;
  }
```

## reveal_clean_17506_2555
- **IDs**: `reveal:train:17506` -> `reveal:train:2555` | **func**: `_UTF16LEGetNextUChar` | **project**: `chrome` | **sim**: 0.9986 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static UChar32 _UTF16LEGetNextUChar ( UConverterToUnicodeArgs * pArgs , UErrorCode * err )`
- **after_sig**: `static UChar32 U_CALLCONV _UTF16LEGetNextUChar ( UConverterToUnicodeArgs * pArgs , UErrorCode * err )`
```diff
--- reveal:train:17506
+++ reveal:train:2555
@@ -1,6 +1,6 @@
-static UChar32 _UTF16LEGetNextUChar ( UConverterToUnicodeArgs * pArgs , UErrorCode * err ) {
+static UChar32 U_CALLCONV _UTF16LEGetNextUChar ( UConverterToUnicodeArgs * pArgs , UErrorCode * err ) {
  const uint8_t * s , * sourceLimit ;
  UChar32 c ;
  if ( pArgs -> converter -> mode < 8 ) {
  return UCNV_GET_NEXT_UCHAR_USE_TO_U ;
  }
```

## reveal_clean_17511_7913
- **IDs**: `reveal:train:17511` -> `reveal:train:7913` | **func**: `u_scanf_percent_handler` | **project**: `chrome` | **sim**: 0.9758 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:17511
+++ reveal:train:7913
@@ -1,6 +1,8 @@
 static int32_t u_scanf_percent_handler ( UFILE * input , u_scanf_spec_info * info , ufmt_args * args , const UChar * fmt , int32_t * fmtConsumed , int32_t * argConverted ) {
+ ( void ) fmt ;
+ ( void ) fmtConsumed ;
  int32_t len ;
  double num ;
  UNumberFormat * format ;
  int32_t parsePos = 0 ;
  UErrorCode status = U_ZERO_ERROR ;
```

## reveal_clean_17518_17931
- **IDs**: `reveal:train:17518` -> `reveal:train:17931` | **func**: `calc_arf_boost` | **project**: `chrome` | **sim**: 0.9899 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:17518
+++ reveal:train:17931
@@ -18,11 +18,11 @@
  flash_detected = detect_flash ( twopass , i + offset ) || detect_flash ( twopass , i + offset + 1 ) ;
  if ( ! flash_detected ) {
  decay_accumulator *= get_prediction_decay_rate ( & cpi -> common , this_frame ) ;
  decay_accumulator = decay_accumulator < MIN_DECAY_FACTOR ? MIN_DECAY_FACTOR : decay_accumulator ;
  }
- boost_score += decay_accumulator * calc_frame_boost ( twopass , this_frame , this_frame_mv_in_out ) ;
+ boost_score += decay_accumulator * calc_frame_boost ( cpi , this_frame , this_frame_mv_in_out , GF_MAX_BOOST ) ;
  }
  * f_boost = ( int ) boost_score ;
  boost_score = 0.0 ;
  mv_ratio_accumulator = 0.0 ;
  decay_accumulator = 1.0 ;
@@ -38,11 +38,11 @@
  flash_detected = detect_flash ( twopass , i + offset ) || detect_flash ( twopass , i + offset + 1 ) ;
  if ( ! flash_detected ) {
  decay_accumulator *= get_prediction_decay_rate ( & cpi -> common , this_frame ) ;
  decay_accumulator = decay_accumulator < MIN_DECAY_FACTOR ? MIN_DECAY_FACTOR : decay_accumulator ;
  }
- boost_score += decay_accumulator * calc_frame_boost ( twopass , this_frame , this_frame_mv_in_out ) ;
+ boost_score += decay_accumulator * calc_frame_boost ( cpi , this_frame , this_frame_mv_in_out , GF_MAX_BOOST ) ;
  }
  * b_boost = ( int ) boost_score ;
  arf_boost = ( * f_boost + * b_boost ) ;
  if ( arf_boost < ( ( b_frames + f_frames ) * 20 ) ) arf_boost = ( ( b_frames + f_frames ) * 20 ) ;
  return arf_boost ;
```

## reveal_clean_17572_17059
- **IDs**: `reveal:train:17572` -> `reveal:train:17059` | **func**: `_SCSUToUnicode` | **project**: `chrome` | **sim**: 0.9996 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _SCSUToUnicode ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
- **after_sig**: `static void U_CALLCONV _SCSUToUnicode ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
```diff
--- reveal:train:17572
+++ reveal:train:17059
@@ -1,6 +1,6 @@
-static void _SCSUToUnicode ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
+static void U_CALLCONV _SCSUToUnicode ( UConverterToUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
  UConverter * cnv ;
  SCSUData * scsu ;
  const uint8_t * source , * sourceLimit ;
  UChar * target ;
  const UChar * targetLimit ;
```

## reveal_clean_17599_8641
- **IDs**: `reveal:train:17599` -> `reveal:train:8641` | **func**: `vp9_xform_quant` | **project**: `chrome` | **sim**: 0.9934 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:17599
+++ reveal:train:8641
@@ -1,13 +1,13 @@
 void vp9_xform_quant ( MACROBLOCK * x , int plane , int block , BLOCK_SIZE plane_bsize , TX_SIZE tx_size ) {
  MACROBLOCKD * const xd = & x -> e_mbd ;
  const struct macroblock_plane * const p = & x -> plane [ plane ] ;
  const struct macroblockd_plane * const pd = & xd -> plane [ plane ] ;
  const scan_order * const scan_order = & vp9_default_scan_orders [ tx_size ] ;
- int16_t * const coeff = BLOCK_OFFSET ( p -> coeff , block ) ;
- int16_t * const qcoeff = BLOCK_OFFSET ( p -> qcoeff , block ) ;
- int16_t * const dqcoeff = BLOCK_OFFSET ( pd -> dqcoeff , block ) ;
+ tran_low_t * const coeff = BLOCK_OFFSET ( p -> coeff , block ) ;
+ tran_low_t * const qcoeff = BLOCK_OFFSET ( p -> qcoeff , block ) ;
+ tran_low_t * const dqcoeff = BLOCK_OFFSET ( pd -> dqcoeff , block ) ;
  uint16_t * const eob = & p -> eobs [ block ] ;
  const int diff_stride = 4 * num_4x4_blocks_wide_lookup [ plane_bsize ] ;
  int i , j ;
  const int16_t * src_diff ;
  txfrm_block_to_raster_xy ( plane_bsize , tx_size , block , & i , & j ) ;
```

## reveal_clean_17619_17218
- **IDs**: `reveal:train:17619` -> `reveal:train:17218` | **func**: `main` | **project**: `debian` | **sim**: 0.9965 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:17619
+++ reveal:train:17218
@@ -550,10 +550,11 @@
  Utils : : HeaderValueList whitelistCookies ;
  Variables esi_vars ( "vars_test" , & Debug , & Error , whitelistCookies ) ;
  esi_vars . populate ( HttpHeader ( "hdr1" , - 1 , "hval1" , - 1 ) ) ;
  esi_vars . populate ( HttpHeader ( "Hdr2" , - 1 , "hval2" , - 1 ) ) ;
  esi_vars . populate ( HttpHeader ( "@Intenal-hdr1" , - 1 , "internal-hval1" , - 1 ) ) ;
+ esi_vars . populate ( HttpHeader ( "cookie" , - 1 , "x=y" , - 1 ) ) ;
  assert ( esi_vars . getValue ( "HTTP_HEADER{
 hdr1}
 " ) == "hval1" ) ;
  assert ( esi_vars . getValue ( "HTTP_HEADER{
 hdr2}
@@ -565,10 +566,13 @@
 non-existent}
 " ) == "" ) ;
  assert ( esi_vars . getValue ( "HTTP_HEADER{
 @Intenal-hdr1}
 " ) == "internal-hval1" ) ;
+ assert ( esi_vars . getValue ( "HTTP_HEADER{
+cookie}
+" ) == "" ) ;
  }
  {
  cout << endl << "===================== Test 6" << endl ;
  Utils : : HeaderValueList whitelistCookies ;
  whitelistCookies . push_back ( "*" ) ;
```

## reveal_clean_17622_10147
- **IDs**: `reveal:train:17622` -> `reveal:train:10147` | **func**: `dtls1_process_record` | **project**: `debian` | **sim**: 0.9907 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (call_added)
- **before_sig**: `int dtls1_process_record ( SSL * s )`
- **after_sig**: `int dtls1_process_record ( SSL * s , DTLS1_BITMAP * bitmap )`
```diff
--- reveal:train:17622
+++ reveal:train:10147
@@ -1,6 +1,6 @@
-int dtls1_process_record ( SSL * s ) {
+int dtls1_process_record ( SSL * s , DTLS1_BITMAP * bitmap ) {
  int i , al ;
  int enc_err ;
  SSL_SESSION * sess ;
  SSL3_RECORD * rr ;
  unsigned int mac_size ;
@@ -74,9 +74,10 @@
  SSLerr ( SSL_F_DTLS1_PROCESS_RECORD , SSL_R_DATA_LENGTH_TOO_LONG ) ;
  goto f_err ;
  }
  rr -> off = 0 ;
  RECORD_LAYER_reset_packet_length ( & s -> rlayer ) ;
+ dtls1_record_bitmap_update ( s , bitmap ) ;
  return ( 1 ) ;
  f_err : ssl3_send_alert ( s , SSL3_AL_FATAL , al ) ;
  err : return ( 0 ) ;
  }
```

## reveal_clean_17665_6237
- **IDs**: `reveal:train:17665` -> `reveal:train:6237` | **func**: `qcms_transform_module_clut_only` | **project**: `chrome` | **sim**: 0.994 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:17665
+++ reveal:train:6237
@@ -4,10 +4,11 @@
  int x_len = transform -> grid_size ;
  int len = x_len * x_len ;
  float * r_table = transform -> r_clut ;
  float * g_table = transform -> g_clut ;
  float * b_table = transform -> b_clut ;
+ assert ( transform -> grid_size >= 1 ) ;
  for ( i = 0 ;
  i < length ;
  i ++ ) {
  float linear_r = * src ++ ;
  float linear_g = * src ++ ;
```

## reveal_clean_17668_4980
- **IDs**: `reveal:train:17668` -> `reveal:train:4980` | **func**: `parseExtensionObject` | **project**: `debian` | **sim**: 0.8551 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:17668
+++ reveal:train:4980
@@ -5,11 +5,18 @@
  gint iOffset = * pOffset ;
  guint8 EncodingMask ;
  guint32 TypeId ;
  proto_tree * extobj_tree ;
  proto_item * ti ;
+ guint opcua_nested_count ;
  extobj_tree = proto_tree_add_subtree_format ( tree , tvb , * pOffset , - 1 , ett_opcua_extensionobject , & ti , "%s: ExtensionObject" , szFieldName ) ;
+ opcua_nested_count = GPOINTER_TO_UINT ( p_get_proto_data ( pinfo -> pool , pinfo , proto_opcua , 0 ) ) ;
+ if ( ++ opcua_nested_count > MAX_NESTING_DEPTH ) {
+ expert_add_info ( pinfo , ti , & ei_nesting_depth ) ;
+ return ;
+ }
+ p_add_proto_data ( pinfo -> pool , pinfo , proto_opcua , 0 , GUINT_TO_POINTER ( opcua_nested_count ) ) ;
  TypeId = getExtensionObjectType ( tvb , & iOffset ) ;
  parseExpandedNodeId ( extobj_tree , tvb , pinfo , & iOffset , "TypeId" ) ;
  EncodingMask = tvb_get_guint8 ( tvb , iOffset ) ;
  proto_tree_add_bitmask ( extobj_tree , tvb , iOffset , hf_opcua_extobj_mask , ett_opcua_extensionobject_encodingmask , extobj_mask , ENC_LITTLE_ENDIAN ) ;
  iOffset ++ ;
```

## reveal_clean_17696_17109
- **IDs**: `reveal:train:17696` -> `reveal:train:17109` | **func**: `encode_block_pass1` | **project**: `chrome` | **sim**: 0.9944 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:17696
+++ reveal:train:17109
@@ -1,11 +1,11 @@
 static void encode_block_pass1 ( int plane , int block , BLOCK_SIZE plane_bsize , TX_SIZE tx_size , void * arg ) {
  MACROBLOCK * const x = ( MACROBLOCK * ) arg ;
  MACROBLOCKD * const xd = & x -> e_mbd ;
  struct macroblock_plane * const p = & x -> plane [ plane ] ;
  struct macroblockd_plane * const pd = & xd -> plane [ plane ] ;
- int16_t * const dqcoeff = BLOCK_OFFSET ( pd -> dqcoeff , block ) ;
+ tran_low_t * const dqcoeff = BLOCK_OFFSET ( pd -> dqcoeff , block ) ;
  int i , j ;
  uint8_t * dst ;
  txfrm_block_to_raster_xy ( plane_bsize , tx_size , block , & i , & j ) ;
  dst = & pd -> dst . buf [ 4 * j * pd -> dst . stride + 4 * i ] ;
  vp9_xform_quant ( x , plane , block , plane_bsize , tx_size ) ;
```

## reveal_clean_17705_8855
- **IDs**: `reveal:train:17705` -> `reveal:train:8855` | **func**: `msrle_decode_frame` | **project**: `debian` | **sim**: 0.9369 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:17705
+++ reveal:train:8855
@@ -4,13 +4,11 @@
  MsrleContext * s = avctx -> priv_data ;
  int istride = FFALIGN ( avctx -> width * avctx -> bits_per_coded_sample , 32 ) / 8 ;
  int ret ;
  s -> buf = buf ;
  s -> size = buf_size ;
- s -> frame . reference = 1 ;
- s -> frame . buffer_hints = FF_BUFFER_HINTS_VALID | FF_BUFFER_HINTS_PRESERVE | FF_BUFFER_HINTS_REUSABLE ;
- if ( ( ret = avctx -> reget_buffer ( avctx , & s -> frame ) ) < 0 ) {
+ if ( ( ret = ff_reget_buffer ( avctx , & s -> frame ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "reget_buffer() failed\n" ) ;
  return ret ;
  }
  if ( avctx -> bits_per_coded_sample <= 8 ) {
  const uint8_t * pal = av_packet_get_side_data ( avpkt , AV_PKT_DATA_PALETTE , NULL ) ;
@@ -46,9 +44,9 @@
  }
  else {
  bytestream2_init ( & s -> gb , buf , buf_size ) ;
  ff_msrle_decode ( avctx , ( AVPicture * ) & s -> frame , avctx -> bits_per_coded_sample , & s -> gb ) ;
  }
+ if ( ( ret = av_frame_ref ( data , & s -> frame ) ) < 0 ) return ret ;
  * got_frame = 1 ;
- * ( AVFrame * ) data = s -> frame ;
  return buf_size ;
  }
```

## reveal_clean_17731_12810
- **IDs**: `reveal:train:17731` -> `reveal:train:12810` | **func**: `compareFallbacks` | **project**: `chrome` | **sim**: 0.9362 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: False (statement_added)
- **before_sig**: `static int32_t compareFallbacks ( const void * context , const void * fb1 , const void * fb2 )`
- **after_sig**: `static int32_t U_CALLCONV compareFallbacks ( const void * context , const void * fb1 , const void * fb2 )`
```diff
--- reveal:train:17731
+++ reveal:train:12810
@@ -1,3 +1,4 @@
-static int32_t compareFallbacks ( const void * context , const void * fb1 , const void * fb2 ) {
+static int32_t U_CALLCONV compareFallbacks ( const void * context , const void * fb1 , const void * fb2 ) {
+ ( void ) context ;
  return ( ( const _MBCSToUFallback * ) fb1 ) -> offset - ( ( const _MBCSToUFallback * ) fb2 ) -> offset ;
  }
```

## reveal_clean_17750_12416
- **IDs**: `reveal:train:17750` -> `reveal:train:12416` | **func**: `encode_frame_to_data_rate` | **project**: `chrome` | **sim**: 0.9949 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:17750
+++ reveal:train:12416
@@ -257,11 +257,16 @@
  q_low = cpi -> active_best_quality ;
  q_high = cpi -> active_worst_quality ;
  # endif vp8_save_coding_context ( cpi ) ;
  loop_count = 0 ;
  scale_and_extend_source ( cpi -> un_scaled_source , cpi ) ;
- # if ! ( CONFIG_REALTIME_ONLY ) && CONFIG_POSTPROC && ! ( CONFIG_TEMPORAL_DENOISING ) if ( cpi -> oxcf . noise_sensitivity > 0 ) {
+ # if CONFIG_TEMPORAL_DENOISING && CONFIG_POSTPROC if ( cpi -> oxcf . noise_sensitivity >= 3 ) {
+ if ( cpi -> denoiser . denoise_pars . spatial_blur != 0 ) {
+ vp8_de_noise ( cm , cpi -> Source , cpi -> Source , cpi -> denoiser . denoise_pars . spatial_blur , 1 , 0 , 0 ) ;
+ }
+ }
+ # endif # if ! ( CONFIG_REALTIME_ONLY ) && CONFIG_POSTPROC && ! ( CONFIG_TEMPORAL_DENOISING ) if ( cpi -> oxcf . noise_sensitivity > 0 ) {
  unsigned char * src ;
  int l = 0 ;
  switch ( cpi -> oxcf . noise_sensitivity ) {
  case 1 : l = 20 ;
  break ;
@@ -275,14 +280,14 @@
  break ;
  case 6 : l = 150 ;
  break ;
  }
  if ( cm -> frame_type == KEY_FRAME ) {
- vp8_de_noise ( cm , cpi -> Source , cpi -> Source , l , 1 , 0 ) ;
- }
- else {
- vp8_de_noise ( cm , cpi -> Source , cpi -> Source , l , 1 , 0 ) ;
+ vp8_de_noise ( cm , cpi -> Source , cpi -> Source , l , 1 , 0 , 1 ) ;
+ }
+ else {
+ vp8_de_noise ( cm , cpi -> Source , cpi -> Source , l , 1 , 0 , 1 ) ;
  src = cpi -> Source -> y_buffer ;
  if ( cpi -> Source -> y_stride < 0 ) {
  src += cpi -> Source -> y_stride * ( cpi -> Source -> y_height - 1 ) ;
  }
  }
```

## reveal_clean_17826_11108
- **IDs**: `reveal:train:17826` -> `reveal:train:11108` | **func**: `vp9_idct4x4_add` | **project**: `chrome` | **sim**: 0.9778 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (rename)
- **before_sig**: `void vp9_idct4x4_add ( const int16_t * input , uint8_t * dest , int stride , int eob )`
- **after_sig**: `void vp9_idct4x4_add ( const tran_low_t * input , uint8_t * dest , int stride , int eob )`
```diff
--- reveal:train:17826
+++ reveal:train:11108
@@ -1,4 +1,4 @@
-void vp9_idct4x4_add ( const int16_t * input , uint8_t * dest , int stride , int eob ) {
+void vp9_idct4x4_add ( const tran_low_t * input , uint8_t * dest , int stride , int eob ) {
  if ( eob > 1 ) vp9_idct4x4_16_add ( input , dest , stride ) ;
  else vp9_idct4x4_1_add ( input , dest , stride ) ;
  }
```

## reveal_clean_17834_14622
- **IDs**: `reveal:train:17834` -> `reveal:train:14622` | **func**: `DecodeAsn1DerSet` | **project**: `debian` | **sim**: 0.9553 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (null_check)
```diff
--- reveal:train:17834
+++ reveal:train:14622
@@ -22,16 +22,20 @@
  SCFree ( node ) ;
  return NULL ;
  }
  }
  node -> length = d_length + ( d_ptr - buffer ) ;
- if ( node -> length > max_size ) {
+ if ( node -> length > max_size || node -> length < d_length ) {
  if ( errcode ) * errcode = ERR_DER_ELEMENT_SIZE_TOO_BIG ;
  SCFree ( node ) ;
  return NULL ;
  }
  seq_index = 0 ;
  el_max_size = max_size - ( d_ptr - buffer ) ;
  child = DecodeAsn1DerGeneric ( d_ptr , el_max_size , depth , seq_index , errcode ) ;
+ if ( child == NULL ) {
+ DerFree ( node ) ;
+ return NULL ;
+ }
  node -> data = child ;
  return ( Asn1Generic * ) node ;
  }
```
