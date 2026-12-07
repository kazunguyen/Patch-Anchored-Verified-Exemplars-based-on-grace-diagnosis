# ReVeal Stage 1 Candidates — Batch 21/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_16118_16353
- **IDs**: `reveal:train:16118` -> `reveal:train:16353` | **func**: `gs_main_finit` | **project**: `debian` | **sim**: 0.9721 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (null_check)
```diff
--- reveal:train:16118
+++ reveal:train:16353
@@ -43,10 +43,14 @@
  }
  # ifdef MEMENTO_SQUEEZE_BUILD if ( code != gs_error_VMerror ) return gs_error_Fatal ;
  # else return gs_error_Fatal ;
  # endif }
  i_ctx_p = minst -> i_ctx_p ;
+ }
+ if ( i_ctx_p -> pgs != NULL && i_ctx_p -> pgs -> device != NULL && gx_device_is_null ( i_ctx_p -> pgs -> device ) ) {
+ int code = gs_grestoreall ( i_ctx_p -> pgs ) ;
+ if ( code < 0 ) return_error ( gs_error_Fatal ) ;
  }
  if ( i_ctx_p -> pgs != NULL && i_ctx_p -> pgs -> device != NULL ) {
  gx_device * pdev = i_ctx_p -> pgs -> device ;
  const char * dname = pdev -> dname ;
  rc_adjust ( pdev , 1 , "gs_main_finit" ) ;
```

## reveal_clean_16122_2563
- **IDs**: `reveal:train:16122` -> `reveal:train:2563` | **func**: `format` | **project**: `debian` | **sim**: 0.95 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:16122
+++ reveal:train:2563
@@ -4,14 +4,14 @@
  int len , len2 ;
  va_list ap ;
  command = extcmd_get_name ( id ) ;
  len = snprintf ( cmd , sizeof ( cmd ) - 1 , "[%lu] %s;
 " , time ( NULL ) , command ) ;
- if ( len < 0 ) return ERROR ;
+ if ( len < 0 || len >= sizeof ( cmd ) ) return ERROR ;
  if ( fmt ) {
  va_start ( ap , fmt ) ;
  len2 = vsnprintf ( & cmd [ len ] , sizeof ( cmd ) - len - 1 , fmt , ap ) ;
  va_end ( ap ) ;
- if ( len2 < 0 ) return ERROR ;
+ if ( len2 < 0 || len2 >= sizeof ( cmd ) - len ) return ERROR ;
  }
  return write_command_to_file ( cmd ) ;
  }
```

## reveal_clean_16123_780
- **IDs**: `reveal:train:16123` -> `reveal:train:780` | **func**: `evbuffer_add_vprintf` | **project**: `chrome` | **sim**: 0.9788 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (condition_added)
```diff
--- reveal:train:16123
+++ reveal:train:780
@@ -2,11 +2,11 @@
  char * buffer ;
  size_t space ;
  size_t oldoff = buf -> off ;
  int sz ;
  va_list aq ;
- evbuffer_expand ( buf , 64 ) ;
+ if ( evbuffer_expand ( buf , 64 ) < 0 ) return ( - 1 ) ;
  for ( ;
  ;
  ) {
  size_t used = buf -> misalign + buf -> off ;
  buffer = ( char * ) buf -> buffer + buf -> off ;
```

## reveal_clean_16138_674
- **IDs**: `reveal:train:16138` -> `reveal:train:674` | **func**: `load_tile` | **project**: `debian` | **sim**: 0.9865 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:16138
+++ reveal:train:674
@@ -3,11 +3,11 @@
  register ssize_t x ;
  register Quantum * q ;
  ssize_t count ;
  unsigned char * graydata ;
  XCFPixelInfo * xcfdata , * xcfodata ;
- xcfdata = ( XCFPixelInfo * ) AcquireQuantumMemory ( data_length , sizeof ( * xcfdata ) ) ;
+ xcfdata = ( XCFPixelInfo * ) AcquireQuantumMemory ( MagickMax ( data_length , tile_image -> columns * tile_image -> rows ) , sizeof ( * xcfdata ) ) ;
  if ( xcfdata == ( XCFPixelInfo * ) NULL ) ThrowBinaryException ( ResourceLimitError , "MemoryAllocationFailed" , image -> filename ) ;
  xcfodata = xcfdata ;
  graydata = ( unsigned char * ) xcfdata ;
  count = ReadBlob ( image , data_length , ( unsigned char * ) xcfdata ) ;
  if ( count != ( ssize_t ) data_length ) ThrowBinaryException ( CorruptImageError , "NotEnoughPixelData" , image -> filename ) ;
```

## reveal_clean_16143_3522
- **IDs**: `reveal:train:16143` -> `reveal:train:3522` | **func**: `vp9_init_layer_context` | **project**: `chrome` | **sim**: 0.9955 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:16143
+++ reveal:train:3522
@@ -1,11 +1,11 @@
 void vp9_init_layer_context ( VP9_COMP * const cpi ) {
  SVC * const svc = & cpi -> svc ;
  const VP9EncoderConfig * const oxcf = & cpi -> oxcf ;
  int layer ;
  int layer_end ;
- int alt_ref_idx = svc -> number_spatial_layers * svc -> number_temporal_layers ;
+ int alt_ref_idx = svc -> number_spatial_layers ;
  svc -> spatial_layer_id = 0 ;
  svc -> temporal_layer_id = 0 ;
  if ( svc -> number_temporal_layers > 1 && cpi -> oxcf . rc_mode == VPX_CBR ) {
  layer_end = svc -> number_temporal_layers ;
  }
```

## reveal_clean_16147_5677
- **IDs**: `reveal:train:16147` -> `reveal:train:5677` | **func**: `gcry_mpi_print` | **project**: `debian` | **sim**: 0.9943 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:16147
+++ reveal:train:5677
@@ -11,11 +11,11 @@
  if ( format == GCRYMPI_FMT_STD ) {
  unsigned char * tmp ;
  int extra = 0 ;
  unsigned int n ;
  if ( negative ) return gcry_error ( GPG_ERR_INTERNAL ) ;
- tmp = _gcry_mpi_get_buffer ( a , & n , NULL ) ;
+ tmp = _gcry_mpi_get_buffer ( a , 0 , & n , NULL ) ;
  if ( ! tmp ) return gpg_error_from_syserror ( ) ;
  if ( n && ( * tmp & 0x80 ) ) {
  n ++ ;
  extra = 1 ;
  }
@@ -35,11 +35,11 @@
  else if ( format == GCRYMPI_FMT_USG ) {
  unsigned int n = ( nbits + 7 ) / 8 ;
  if ( buffer && n > len ) return gcry_error ( GPG_ERR_TOO_SHORT ) ;
  if ( buffer ) {
  unsigned char * tmp ;
- tmp = _gcry_mpi_get_buffer ( a , & n , NULL ) ;
+ tmp = _gcry_mpi_get_buffer ( a , 0 , & n , NULL ) ;
  if ( ! tmp ) return gpg_error_from_syserror ( ) ;
  memcpy ( buffer , tmp , n ) ;
  gcry_free ( tmp ) ;
  }
  * nwritten = n ;
@@ -52,11 +52,11 @@
  if ( buffer ) {
  unsigned char * tmp ;
  unsigned char * s = buffer ;
  s [ 0 ] = nbits >> 8 ;
  s [ 1 ] = nbits ;
- tmp = _gcry_mpi_get_buffer ( a , & n , NULL ) ;
+ tmp = _gcry_mpi_get_buffer ( a , 0 , & n , NULL ) ;
  if ( ! tmp ) return gpg_error_from_syserror ( ) ;
  memcpy ( s + 2 , tmp , n ) ;
  gcry_free ( tmp ) ;
  }
  * nwritten = n + 2 ;
@@ -65,11 +65,11 @@
  else if ( format == GCRYMPI_FMT_SSH ) {
  unsigned char * tmp ;
  int extra = 0 ;
  unsigned int n ;
  if ( negative ) return gcry_error ( GPG_ERR_INTERNAL ) ;
- tmp = _gcry_mpi_get_buffer ( a , & n , NULL ) ;
+ tmp = _gcry_mpi_get_buffer ( a , 0 , & n , NULL ) ;
  if ( ! tmp ) return gpg_error_from_syserror ( ) ;
  if ( n && ( * tmp & 0x80 ) ) {
  n ++ ;
  extra = 1 ;
  }
@@ -93,11 +93,11 @@
  else if ( format == GCRYMPI_FMT_HEX ) {
  unsigned char * tmp ;
  int i ;
  int extra = 0 ;
  unsigned int n = 0 ;
- tmp = _gcry_mpi_get_buffer ( a , & n , NULL ) ;
+ tmp = _gcry_mpi_get_buffer ( a , 0 , & n , NULL ) ;
  if ( ! tmp ) return gpg_error_from_syserror ( ) ;
  if ( ! n || ( * tmp & 0x80 ) ) extra = 2 ;
  if ( buffer && 2 * n + extra + negative + 1 > len ) {
  gcry_free ( tmp ) ;
  return gcry_error ( GPG_ERR_TOO_SHORT ) ;
```

## reveal_clean_16187_3210
- **IDs**: `reveal:train:16187` -> `reveal:train:3210` | **func**: `T_UConverter_toUnicode_UTF32_LE_OFFSET_LOGIC` | **project**: `chrome` | **sim**: 0.9989 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void T_UConverter_toUnicode_UTF32_LE_OFFSET_LOGIC ( UConverterToUnicodeArgs * args , UErrorCode * err )`
- **after_sig**: `static void U_CALLCONV T_UConverter_toUnicode_UTF32_LE_OFFSET_LOGIC ( UConverterToUnicodeArgs * args , UErrorCode * err )`
```diff
--- reveal:train:16187
+++ reveal:train:3210
@@ -1,6 +1,6 @@
-static void T_UConverter_toUnicode_UTF32_LE_OFFSET_LOGIC ( UConverterToUnicodeArgs * args , UErrorCode * err ) {
+static void U_CALLCONV T_UConverter_toUnicode_UTF32_LE_OFFSET_LOGIC ( UConverterToUnicodeArgs * args , UErrorCode * err ) {
  const unsigned char * mySource = ( unsigned char * ) args -> source ;
  UChar * myTarget = args -> target ;
  int32_t * myOffsets = args -> offsets ;
  const unsigned char * sourceLimit = ( unsigned char * ) args -> sourceLimit ;
  const UChar * targetLimit = args -> targetLimit ;
```

## reveal_clean_16205_11745
- **IDs**: `reveal:train:16205` -> `reveal:train:11745` | **func**: `dissect_q931_ie_cs7` | **project**: `debian` | **sim**: 0.9787 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:16205
+++ reveal:train:11745
@@ -1,4 +1,4 @@
 static int dissect_q931_ie_cs7 ( tvbuff_t * tvb , packet_info * pinfo , proto_tree * tree , void * data _U_ ) {
- dissect_q931_IEs ( tvb , pinfo , NULL , tree , FALSE , 0 , 7 ) ;
+ dissect_q931_IEs ( tvb , pinfo , NULL , tree , FALSE , 0 , 7 , NULL ) ;
  return tvb_captured_length ( tvb ) ;
  }
```

## reveal_clean_16207_7291
- **IDs**: `reveal:train:16207` -> `reveal:train:7291` | **func**: `xps_begin_opacity` | **project**: `debian` | **sim**: 0.9959 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:16207
+++ reveal:train:7291
@@ -7,11 +7,11 @@
  char * scb_opacity_att = fz_xml_att ( opacity_mask_tag , "Opacity" ) ;
  char * scb_color_att = fz_xml_att ( opacity_mask_tag , "Color" ) ;
  if ( scb_opacity_att ) opacity = opacity * fz_atof ( scb_opacity_att ) ;
  if ( scb_color_att ) {
  fz_colorspace * colorspace ;
- float samples [ 32 ] ;
+ float samples [ FZ_MAX_COLORS ] ;
  xps_parse_color ( doc , base_uri , scb_color_att , & colorspace , samples ) ;
  opacity = opacity * samples [ 0 ] ;
  }
  opacity_mask_tag = NULL ;
  }
```

## reveal_clean_16239_7164
- **IDs**: `reveal:train:16239` -> `reveal:train:7164` | **func**: `on_accept` | **project**: `debian` | **sim**: 0.9782 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:16239
+++ reveal:train:7164
@@ -4,10 +4,14 @@
  FILE * out ;
  if ( ! stream -> read_all ( stream , & len , sizeof ( len ) ) ) {
  if ( errno != EWOULDBLOCK ) {
  DBG1 ( DBG_CFG , "reading length of stroke message failed: %s" , strerror ( errno ) ) ;
  }
+ return FALSE ;
+ }
+ if ( len < offsetof ( stroke_msg_t , buffer ) ) {
+ DBG1 ( DBG_CFG , "invalid stroke message length %d" , len ) ;
  return FALSE ;
  }
  msg = malloc ( len + 1 ) ;
  msg -> length = len ;
  if ( ! stream -> read_all ( stream , ( char * ) msg + sizeof ( len ) , len - sizeof ( len ) ) ) {
```

## reveal_clean_16261_17729
- **IDs**: `reveal:train:16261` -> `reveal:train:17729` | **func**: `evhttp_read` | **project**: `chrome` | **sim**: 0.9883 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:16261
+++ reveal:train:17729
@@ -19,10 +19,11 @@
  evhttp_add_event ( & evcon -> ev , evcon -> timeout , HTTP_READ_TIMEOUT ) ;
  }
  return ;
  }
  else if ( n == 0 ) {
+ evcon -> state = EVCON_DISCONNECTED ;
  evhttp_connection_done ( evcon ) ;
  return ;
  }
  switch ( evcon -> state ) {
  case EVCON_READING_FIRSTLINE : evhttp_read_firstline ( evcon , req ) ;
```

## reveal_clean_16302_9534
- **IDs**: `reveal:train:16302` -> `reveal:train:9534` | **func**: `decode_pic` | **project**: `debian` | **sim**: 0.9676 | **n_edits**: 5 | **sig_changed**: False | **old_acc**: False (resource_release)
```diff
--- reveal:train:16302
+++ reveal:train:9534
@@ -1,8 +1,9 @@
 static int decode_pic ( AVSContext * h ) {
  int skip_count = - 1 ;
  enum cavs_mb mb_type ;
+ av_frame_unref ( h -> cur . f ) ;
  skip_bits ( & h -> gb , 16 ) ;
  if ( h -> stc == PIC_PB_START_CODE ) {
  h -> cur . f -> pict_type = get_bits ( & h -> gb , 2 ) + AV_PICTURE_TYPE_I ;
  if ( h -> cur . f -> pict_type > AV_PICTURE_TYPE_B ) {
  av_log ( h -> avctx , AV_LOG_ERROR , "illegal picture type\n" ) ;
@@ -15,12 +16,11 @@
  if ( get_bits1 ( & h -> gb ) ) skip_bits ( & h -> gb , 24 ) ;
  if ( h -> low_delay || ! ( show_bits ( & h -> gb , 9 ) & 1 ) ) h -> stream_revision = 1 ;
  else if ( show_bits ( & h -> gb , 11 ) & 3 ) h -> stream_revision = 1 ;
  if ( h -> stream_revision > 0 ) skip_bits ( & h -> gb , 1 ) ;
  }
- if ( h -> cur . f -> data [ 0 ] ) h -> avctx -> release_buffer ( h -> avctx , h -> cur . f ) ;
- ff_get_buffer ( h -> avctx , h -> cur . f ) ;
+ ff_get_buffer ( h -> avctx , h -> cur . f , h -> cur . f -> pict_type == AV_PICTURE_TYPE_B ? 0 : AV_GET_BUFFER_FLAG_REF ) ;
  if ( ! h -> edge_emu_buffer ) {
  int alloc_size = FFALIGN ( FFABS ( h -> cur . f -> linesize [ 0 ] ) + 32 , 32 ) ;
  h -> edge_emu_buffer = av_mallocz ( alloc_size * 2 * 24 ) ;
  if ( ! h -> edge_emu_buffer ) return AVERROR ( ENOMEM ) ;
  }
@@ -104,11 +104,11 @@
  }
  }
  while ( ff_cavs_next_mb ( h ) ) ;
  }
  if ( h -> cur . f -> pict_type != AV_PICTURE_TYPE_B ) {
- if ( h -> DPB [ 1 ] . f -> data [ 0 ] ) h -> avctx -> release_buffer ( h -> avctx , h -> DPB [ 1 ] . f ) ;
+ av_frame_unref ( h -> DPB [ 1 ] . f ) ;
  FFSWAP ( AVSFrame , h -> cur , h -> DPB [ 1 ] ) ;
  FFSWAP ( AVSFrame , h -> DPB [ 0 ] , h -> DPB [ 1 ] ) ;
  }
  return 0 ;
  }
```

## reveal_clean_16307_5029
- **IDs**: `reveal:train:16307` -> `reveal:train:5029` | **func**: `init_common_variables` | **project**: `debian` | **sim**: 0.9987 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:16307
+++ reveal:train:5029
@@ -3,10 +3,11 @@
  my_decimal_set_zero ( & decimal_zero ) ;
  tzset ( ) ;
  sf_leaking_memory = 0 ;
  max_system_variables . pseudo_thread_id = ( ulong ) ~ 0 ;
  server_start_time = flush_status_time = my_time ( 0 ) ;
+ my_disable_copystat_in_redel = 1 ;
  rpl_filter = new Rpl_filter ;
  binlog_filter = new Rpl_filter ;
  if ( ! rpl_filter || ! binlog_filter ) {
  sql_perror ( "Could not allocate replication and binlog filters" ) ;
  return 1 ;
```

## reveal_clean_16403_11556
- **IDs**: `reveal:train:16403` -> `reveal:train:11556` | **func**: `SSL_state_string` | **project**: `debian` | **sim**: 0.9955 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:16403
+++ reveal:train:11556
@@ -7,10 +7,12 @@
  break ;
  case SSL_ST_CONNECT : str = "CINIT " ;
  break ;
  case SSL_ST_OK : str = "SSLOK " ;
  break ;
+ case SSL_ST_ERR : str = "SSLERR" ;
+ break ;
  # ifndef OPENSSL_NO_SSL2 case SSL2_ST_CLIENT_START_ENCRYPTION : str = "2CSENC" ;
  break ;
  case SSL2_ST_SERVER_START_ENCRYPTION : str = "2SSENC" ;
  break ;
  case SSL2_ST_SEND_CLIENT_HELLO_A : str = "2SCH_A" ;
```

## reveal_clean_16429_11653
- **IDs**: `reveal:train:16429` -> `reveal:train:11653` | **func**: `_appendKeywordsToLanguageTag` | **project**: `chrome` | **sim**: 0.9985 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:16429
+++ reveal:train:11653
@@ -20,11 +20,11 @@
  AttributeListEntry * attr ;
  char * attrValue ;
  char extBuf [ ULOC_KEYWORD_AND_VALUES_CAPACITY ] ;
  char * pExtBuf = extBuf ;
  int32_t extBufCapacity = sizeof ( extBuf ) ;
- const char * bcpKey , * bcpValue ;
+ const char * bcpKey = nullptr , * bcpValue = nullptr ;
  UErrorCode tmpStatus = U_ZERO_ERROR ;
  int32_t keylen ;
  UBool isBcpUExt ;
  while ( TRUE ) {
  key = uenum_next ( keywordEnum , NULL , status ) ;
```

## reveal_clean_16443_8191
- **IDs**: `reveal:train:16443` -> `reveal:train:8191` | **func**: `mark_object` | **project**: `debian` | **sim**: 0.8929 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static void mark_object ( struct object * obj , const struct name_path * path , const char * name , void * data )`
- **after_sig**: `static void mark_object ( struct object * obj , const char * name , void * data )`
```diff
--- reveal:train:16443
+++ reveal:train:8191
@@ -1,3 +1,3 @@
-static void mark_object ( struct object * obj , const struct name_path * path , const char * name , void * data ) {
+static void mark_object ( struct object * obj , const char * name , void * data ) {
  update_progress ( data ) ;
  }
```

## reveal_clean_16450_2197
- **IDs**: `reveal:train:16450` -> `reveal:train:2197` | **func**: `ff_init_qscale_tab` | **project**: `debian` | **sim**: 0.9903 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:16450
+++ reveal:train:2197
@@ -1,7 +1,7 @@
 void ff_init_qscale_tab ( MpegEncContext * s ) {
- int8_t * const qscale_table = s -> current_picture . f . qscale_table ;
+ int8_t * const qscale_table = s -> current_picture . qscale_table ;
  int i ;
  for ( i = 0 ;
  i < s -> mb_num ;
  i ++ ) {
  unsigned int lam = s -> lambda_table [ s -> mb_index2xy [ i ] ] ;
```

## reveal_clean_16457_5560
- **IDs**: `reveal:train:16457` -> `reveal:train:5560` | **func**: `kadmin_modprinc` | **project**: `debian` | **sim**: 0.9547 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (null_check)
```diff
--- reveal:train:16457
+++ reveal:train:5560
@@ -33,10 +33,15 @@
  retval = kadmin_parse_princ_args ( argc , argv , & princ , & mask , & pass , & randkey , & ks_tuple , & n_ks_tuple , "modify_principal" ) ;
  if ( retval || ks_tuple != NULL || randkey || pass ) {
  kadmin_modprinc_usage ( ) ;
  goto cleanup ;
  }
+ if ( mask & KADM5_POLICY ) {
+ if ( ! policy_exists ( princ . policy ) ) {
+ fprintf ( stderr , _ ( "WARNING: policy \"%s\" does not exist\n" ) , princ . policy ) ;
+ }
+ }
  if ( mask ) {
  retval = kadm5_modify_principal ( handle , & princ , mask ) ;
  }
  if ( retval ) {
  com_err ( "modify_principal" , retval , _ ( "while modifying \"%s\"." ) , canon ) ;
```

## reveal_clean_16462_3341
- **IDs**: `reveal:train:16462` -> `reveal:train:3341` | **func**: `u_scanf_count_handler` | **project**: `chrome` | **sim**: 0.9455 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:16462
+++ reveal:train:3341
@@ -1,6 +1,9 @@
 static int32_t u_scanf_count_handler ( UFILE * input , u_scanf_spec_info * info , ufmt_args * args , const UChar * fmt , int32_t * fmtConsumed , int32_t * argConverted ) {
+ ( void ) input ;
+ ( void ) fmt ;
+ ( void ) fmtConsumed ;
  if ( ! info -> fSkipArg ) {
  if ( info -> fIsShort ) * ( int16_t * ) ( args [ 0 ] . ptrValue ) = ( int16_t ) ( UINT16_MAX & info -> fWidth ) ;
  else if ( info -> fIsLongLong ) * ( int64_t * ) ( args [ 0 ] . ptrValue ) = info -> fWidth ;
  else * ( int32_t * ) ( args [ 0 ] . ptrValue ) = ( int32_t ) ( UINT32_MAX & info -> fWidth ) ;
  }
```

## reveal_clean_16498_1549
- **IDs**: `reveal:train:16498` -> `reveal:train:1549` | **func**: `DecodeAsn1DerIA5String` | **project**: `debian` | **sim**: 0.9661 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:16498
+++ reveal:train:1549
@@ -14,11 +14,14 @@
  d_ptr ++ ;
  if ( DecodeAsn1BuildValue ( & d_ptr , & length , numbytes , errcode ) == - 1 ) {
  return NULL ;
  }
  }
- if ( length > max_size ) return NULL ;
+ if ( length == UINT32_MAX || length > max_size ) {
+ if ( errcode ) * errcode = ERR_DER_ELEMENT_SIZE_TOO_BIG ;
+ return NULL ;
+ }
  a = Asn1GenericNew ( ) ;
  if ( a == NULL ) return NULL ;
  a -> type = ASN1_IA5STRING ;
  a -> strlen = length ;
  a -> str = SCMalloc ( length + 1 ) ;
```

## reveal_clean_16603_6478
- **IDs**: `reveal:train:16603` -> `reveal:train:6478` | **func**: `do_execstack` | **project**: `debian` | **sim**: 0.9328 | **n_edits**: 2 | **sig_changed**: True | **old_acc**: True (null_check)
- **before_sig**: `static int do_execstack ( i_ctx_t * i_ctx_p , bool include_marks , os_ptr op1 )`
- **after_sig**: `static int do_execstack ( i_ctx_t * i_ctx_p , bool include_marks , bool include_oparrays , os_ptr op1 )`
```diff
--- reveal:train:16603
+++ reveal:train:6478
@@ -1,6 +1,6 @@
-static int do_execstack ( i_ctx_t * i_ctx_p , bool include_marks , os_ptr op1 ) {
+static int do_execstack ( i_ctx_t * i_ctx_p , bool include_marks , bool include_oparrays , os_ptr op1 ) {
  os_ptr op = osp ;
  ref * arefs = op1 -> value . refs ;
  uint asize = r_size ( op1 ) ;
  uint i ;
  ref * rq ;
@@ -20,10 +20,12 @@
  case t_struct : case t_astruct : {
  const char * tname = rq -> value . pstruct ? gs_struct_type_name_string ( gs_object_type ( imemory , rq -> value . pstruct ) ) : "NULL" ;
  make_const_string ( rq , a_readonly | avm_foreign , strlen ( tname ) , ( const byte * ) tname ) ;
  break ;
  }
+ case t_array : case t_shortarray : case t_mixedarray : if ( ! include_oparrays && errorexec_find ( i_ctx_p , rq ) < 0 ) make_null ( rq ) ;
+ break ;
  default : ;
  }
  }
  pop ( op - op1 ) ;
  return 0 ;
```

## reveal_clean_16699_2826
- **IDs**: `reveal:train:16699` -> `reveal:train:2826` | **func**: `key_notify_policy_flush` | **project**: `debian` | **sim**: 0.9784 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:16699
+++ reveal:train:2826
@@ -7,9 +7,10 @@
  hdr -> sadb_msg_type = SADB_X_SPDFLUSH ;
  hdr -> sadb_msg_seq = c -> seq ;
  hdr -> sadb_msg_pid = c -> portid ;
  hdr -> sadb_msg_version = PF_KEY_V2 ;
  hdr -> sadb_msg_errno = ( uint8_t ) 0 ;
+ hdr -> sadb_msg_satype = SADB_SATYPE_UNSPEC ;
  hdr -> sadb_msg_len = ( sizeof ( struct sadb_msg ) / sizeof ( uint64_t ) ) ;
  pfkey_broadcast ( skb_out , GFP_ATOMIC , BROADCAST_ALL , NULL , c -> net ) ;
  return 0 ;
  }
```

## reveal_clean_16709_1826
- **IDs**: `reveal:train:16709` -> `reveal:train:1826` | **func**: `_SCSUFromUnicode` | **project**: `chrome` | **sim**: 0.9998 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (qualifier_added)
- **before_sig**: `static void _SCSUFromUnicode ( UConverterFromUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
- **after_sig**: `static void U_CALLCONV _SCSUFromUnicode ( UConverterFromUnicodeArgs * pArgs , UErrorCode * pErrorCode )`
```diff
--- reveal:train:16709
+++ reveal:train:1826
@@ -1,6 +1,6 @@
-static void _SCSUFromUnicode ( UConverterFromUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
+static void U_CALLCONV _SCSUFromUnicode ( UConverterFromUnicodeArgs * pArgs , UErrorCode * pErrorCode ) {
  UConverter * cnv ;
  SCSUData * scsu ;
  const UChar * source , * sourceLimit ;
  uint8_t * target ;
  int32_t targetCapacity ;
```

## reveal_clean_16723_3480
- **IDs**: `reveal:train:16723` -> `reveal:train:3480` | **func**: `GetConnection` | **project**: `debian` | **sim**: 0.9776 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:16723
+++ reveal:train:3480
@@ -7,28 +7,29 @@
  const char * tmpparam ;
  bool need_password ;
  PQconninfoOption * conn_opts = NULL ;
  PQconninfoOption * conn_opt ;
  char * err_msg = NULL ;
+ Assert ( dbname == NULL || connection_string == NULL ) ;
  i = 0 ;
  if ( connection_string ) {
  conn_opts = PQconninfoParse ( connection_string , & err_msg ) ;
  if ( conn_opts == NULL ) {
  fprintf ( stderr , "%s: %s" , progname , err_msg ) ;
  exit ( 1 ) ;
  }
  for ( conn_opt = conn_opts ;
  conn_opt -> keyword != NULL ;
  conn_opt ++ ) {
- if ( conn_opt -> val != NULL && conn_opt -> val [ 0 ] != '\0' ) argcount ++ ;
+ if ( conn_opt -> val != NULL && conn_opt -> val [ 0 ] != '\0' && strcmp ( conn_opt -> keyword , "dbname" ) != 0 ) argcount ++ ;
  }
  keywords = pg_malloc0 ( ( argcount + 1 ) * sizeof ( * keywords ) ) ;
  values = pg_malloc0 ( ( argcount + 1 ) * sizeof ( * values ) ) ;
  for ( conn_opt = conn_opts ;
  conn_opt -> keyword != NULL ;
  conn_opt ++ ) {
- if ( conn_opt -> val != NULL && conn_opt -> val [ 0 ] != '\0' ) {
+ if ( conn_opt -> val != NULL && conn_opt -> val [ 0 ] != '\0' && strcmp ( conn_opt -> keyword , "dbname" ) != 0 ) {
  keywords [ i ] = conn_opt -> keyword ;
  values [ i ] = conn_opt -> val ;
  i ++ ;
  }
  }
```

## reveal_clean_16742_10468
- **IDs**: `reveal:train:16742` -> `reveal:train:10468` | **func**: `dissect_minivideopacket` | **project**: `debian` | **sim**: 0.9915 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:16742
+++ reveal:train:10468
@@ -11,15 +11,15 @@
  if ( iax_packet -> call_data ) {
  item = proto_tree_add_uint ( iax2_tree , hf_iax2_callno , tvb , 0 , 4 , iax_packet -> call_data -> forward_circuit_ids [ 0 ] ) ;
  PROTO_ITEM_SET_GENERATED ( item ) ;
  }
  proto_tree_add_item ( iax2_tree , hf_iax2_minividts , tvb , offset , 2 , ENC_BIG_ENDIAN ) ;
- iax2_add_ts_fields ( pinfo , iax2_tree , iax_packet , ( guint16 ) ts ) ;
+ iax2_add_ts_fields ( pinfo , iax2_tree , tvb , iax_packet , ( guint16 ) ts ) ;
  proto_tree_add_item ( iax2_tree , hf_iax2_minividmarker , tvb , offset , 2 , ENC_BIG_ENDIAN ) ;
  }
  else {
- iax2_add_ts_fields ( pinfo , iax2_tree , iax_packet , ( guint16 ) ts ) ;
+ iax2_add_ts_fields ( pinfo , iax2_tree , tvb , iax_packet , ( guint16 ) ts ) ;
  }
  offset += 2 ;
  col_add_fstr ( pinfo -> cinfo , COL_INFO , "Mini video packet, source call# %d, timestamp %ums%s" , scallno , ts , rtp_marker ? ", Mark" : "" ) ;
  dissect_payload ( tvb , offset , pinfo , iax2_tree , main_tree , ts , TRUE , iax_packet ) ;
  iax_packet -> first_time = FALSE ;
```

## reveal_clean_16744_10339
- **IDs**: `reveal:train:16744` -> `reveal:train:10339` | **func**: `ipvideo_decode_block_opcode_0x2` | **project**: `debian` | **sim**: 0.9745 | **n_edits**: 3 | **sig_changed**: True | **old_acc**: False (argument_changed)
- **before_sig**: `static int ipvideo_decode_block_opcode_0x2 ( IpvideoContext * s )`
- **after_sig**: `static int ipvideo_decode_block_opcode_0x2 ( IpvideoContext * s , AVFrame * frame )`
```diff
--- reveal:train:16744
+++ reveal:train:10339
@@ -1,6 +1,6 @@
-static int ipvideo_decode_block_opcode_0x2 ( IpvideoContext * s ) {
+static int ipvideo_decode_block_opcode_0x2 ( IpvideoContext * s , AVFrame * frame ) {
  unsigned char B ;
  int x , y ;
  if ( ! s -> is_16bpp ) {
  B = bytestream2_get_byte ( & s -> stream_ptr ) ;
  }
@@ -14,7 +14,7 @@
  else {
  x = - 14 + ( ( B - 56 ) % 29 ) ;
  y = 8 + ( ( B - 56 ) / 29 ) ;
  }
  av_dlog ( NULL , " motion byte = %d, (x, y) = (%d, %d)\n" , B , x , y ) ;
- return copy_from ( s , & s -> second_last_frame , x , y ) ;
+ return copy_from ( s , s -> second_last_frame , frame , x , y ) ;
  }
```

## reveal_clean_16764_6384
- **IDs**: `reveal:train:16764` -> `reveal:train:6384` | **func**: `set_ref` | **project**: `chrome` | **sim**: 0.993 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:16764
+++ reveal:train:6384
@@ -1,7 +1,7 @@
 static void set_ref ( VP9_COMMON * const cm , MACROBLOCKD * const xd , int idx , int mi_row , int mi_col ) {
- MB_MODE_INFO * const mbmi = & xd -> mi [ 0 ] -> mbmi ;
+ MB_MODE_INFO * const mbmi = & xd -> mi [ 0 ] . src_mi -> mbmi ;
  RefBuffer * ref_buffer = & cm -> frame_refs [ mbmi -> ref_frame [ idx ] - LAST_FRAME ] ;
  xd -> block_refs [ idx ] = ref_buffer ;
  if ( ! vp9_is_valid_scale ( & ref_buffer -> sf ) ) vpx_internal_error ( & cm -> error , VPX_CODEC_UNSUP_BITSTREAM , "Invalid scale factors" ) ;
  if ( ref_buffer -> buf -> corrupted ) vpx_internal_error ( & cm -> error , VPX_CODEC_CORRUPT_FRAME , "Block reference is corrupt" ) ;
  vp9_setup_pre_planes ( xd , idx , ref_buffer -> buf , mi_row , mi_col , & ref_buffer -> sf ) ;
```

## reveal_clean_16779_3013
- **IDs**: `reveal:train:16779` -> `reveal:train:3013` | **func**: `remoteStreamHandleFinish` | **project**: `debian` | **sim**: 0.9776 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:16779
+++ reveal:train:3013
@@ -5,11 +5,11 @@
  memset ( & rerr , 0 , sizeof rerr ) ;
  stream -> closed = 1 ;
  virStreamEventRemoveCallback ( stream -> st ) ;
  ret = virStreamFinish ( stream -> st ) ;
  if ( ret < 0 ) {
- remoteDispatchConnError ( & rerr , client -> conn ) ;
+ remoteDispatchError ( & rerr ) ;
  return remoteSerializeReplyError ( client , & rerr , & msg -> hdr ) ;
  }
  else {
  if ( remoteSendStreamData ( client , stream , NULL , 0 ) < 0 ) return - 1 ;
  }
```

## reveal_clean_16810_4557
- **IDs**: `reveal:train:16810` -> `reveal:train:4557` | **func**: `idct8` | **project**: `chrome` | **sim**: 0.9908 | **n_edits**: 4 | **sig_changed**: True | **old_acc**: False (variable_changed)
- **before_sig**: `static void idct8 ( const int16_t * input , int16_t * output )`
- **after_sig**: `static void idct8 ( const tran_low_t * input , tran_low_t * output )`
```diff
--- reveal:train:16810
+++ reveal:train:4557
@@ -1,8 +1,8 @@
-static void idct8 ( const int16_t * input , int16_t * output ) {
- int16_t step1 [ 8 ] , step2 [ 8 ] ;
- int temp1 , temp2 ;
+static void idct8 ( const tran_low_t * input , tran_low_t * output ) {
+ tran_low_t step1 [ 8 ] , step2 [ 8 ] ;
+ tran_high_t temp1 , temp2 ;
  step1 [ 0 ] = input [ 0 ] ;
  step1 [ 2 ] = input [ 4 ] ;
  step1 [ 1 ] = input [ 2 ] ;
  step1 [ 3 ] = input [ 6 ] ;
  temp1 = input [ 1 ] * cospi_28_64 - input [ 7 ] * cospi_4_64 ;
```

## reveal_clean_16861_1388
- **IDs**: `reveal:train:16861` -> `reveal:train:1388` | **func**: `save_command` | **project**: `debian` | **sim**: 0.9971 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:16861
+++ reveal:train:1388
@@ -76,10 +76,11 @@
  command_data -> data_length = data_length ;
  if ( data_length == 0 ) command_data -> completed_in_frame = pinfo -> num ;
  else command_data -> completed_in_frame = max_in_frame ;
  command_data -> reassemble_data_length = 0 ;
  command_data -> reassemble_data = ( guint8 * ) wmem_alloc ( wmem_file_scope ( ) , command_data -> data_length ) ;
+ command_data -> reassemble_error_in_frame = 0 ;
  key [ 3 ] . length = 1 ;
  key [ 3 ] . key = & frame_number ;
  key [ 4 ] . length = 0 ;
  key [ 4 ] . key = NULL ;
  wmem_tree_insert32_array ( command_info , key , command_data ) ;
```

## reveal_clean_16899_3290
- **IDs**: `reveal:train:16899` -> `reveal:train:3290` | **func**: `ossl_statem_server_pre_work` | **project**: `debian` | **sim**: 0.9914 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_target_changed)
```diff
--- reveal:train:16899
+++ reveal:train:3290
@@ -1,14 +1,14 @@
 WORK_STATE ossl_statem_server_pre_work ( SSL * s , WORK_STATE wst ) {
  OSSL_STATEM * st = & s -> statem ;
  switch ( st -> hand_state ) {
  case TLS_ST_SW_HELLO_REQ : s -> shutdown = 0 ;
- if ( SSL_IS_DTLS ( s ) ) dtls1_clear_record_buffer ( s ) ;
+ if ( SSL_IS_DTLS ( s ) ) dtls1_clear_sent_buffer ( s ) ;
  break ;
  case DTLS_ST_SW_HELLO_VERIFY_REQUEST : s -> shutdown = 0 ;
  if ( SSL_IS_DTLS ( s ) ) {
- dtls1_clear_record_buffer ( s ) ;
+ dtls1_clear_sent_buffer ( s ) ;
  st -> use_timer = 0 ;
  }
  break ;
  case TLS_ST_SW_SRVR_HELLO : if ( SSL_IS_DTLS ( s ) ) {
  st -> use_timer = 1 ;
```

## reveal_clean_16916_15002
- **IDs**: `reveal:train:16916` -> `reveal:train:15002` | **func**: `decode_udvm_literal_operand` | **project**: `debian` | **sim**: 0.974 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:16916
+++ reveal:train:15002
@@ -2,10 +2,11 @@
  guint bytecode ;
  guint16 operand ;
  guint test_bits ;
  guint offset = operand_address ;
  guint8 temp_data ;
+ if ( operand_address >= UDVM_MEMORY_SIZE ) return - 1 ;
  bytecode = buff [ operand_address ] ;
  test_bits = bytecode >> 7 ;
  if ( test_bits == 1 ) {
  test_bits = bytecode >> 6 ;
  if ( test_bits == 2 ) {
```

## reveal_clean_16929_17962
- **IDs**: `reveal:train:16929` -> `reveal:train:17962` | **func**: `diffie_hellman_sha256` | **project**: `debian` | **sim**: 0.9994 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:16929
+++ reveal:train:17962
@@ -10,11 +10,11 @@
  exchange_state -> x = _libssh2_bn_init ( ) ;
  exchange_state -> e = _libssh2_bn_init ( ) ;
  exchange_state -> f = _libssh2_bn_init_from_bin ( ) ;
  exchange_state -> k = _libssh2_bn_init ( ) ;
  memset ( & exchange_state -> req_state , 0 , sizeof ( packet_require_state_t ) ) ;
- _libssh2_bn_rand ( exchange_state -> x , group_order , 0 , - 1 ) ;
+ _libssh2_bn_rand ( exchange_state -> x , group_order * 8 - 1 , 0 , - 1 ) ;
  _libssh2_bn_mod_exp ( exchange_state -> e , g , exchange_state -> x , p , exchange_state -> ctx ) ;
  exchange_state -> e_packet_len = _libssh2_bn_bytes ( exchange_state -> e ) + 6 ;
  if ( _libssh2_bn_bits ( exchange_state -> e ) % 8 ) {
  exchange_state -> e_packet_len -- ;
  }
```

## reveal_clean_16940_912
- **IDs**: `reveal:train:16940` -> `reveal:train:912` | **func**: `gs_heap_alloc_bytes` | **project**: `debian` | **sim**: 0.9944 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (condition_strengthened)
```diff
--- reveal:train:16940
+++ reveal:train:912
@@ -7,11 +7,11 @@
  if ( size > mmem -> limit - sizeof ( gs_malloc_block_t ) ) {
  set_msg ( "exceeded limit" ) ;
  }
  else {
  uint added = size + sizeof ( gs_malloc_block_t ) ;
- if ( mmem -> limit - added < mmem -> used ) set_msg ( "exceeded limit" ) ;
+ if ( added <= size || mmem -> limit - added < mmem -> used ) set_msg ( "exceeded limit" ) ;
  else if ( ( ptr = ( byte * ) Memento_label ( malloc ( added ) , cname ) ) == 0 ) set_msg ( "failed" ) ;
  else {
  gs_malloc_block_t * bp = ( gs_malloc_block_t * ) ptr ;
  set_msg ( ok_msg ) ;
  if ( mmem -> allocated ) mmem -> allocated -> prev = bp ;
```

## reveal_clean_16954_11132
- **IDs**: `reveal:train:16954` -> `reveal:train:11132` | **func**: `encode_const` | **project**: `debian` | **sim**: 0.9831 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:16954
+++ reveal:train:11132
@@ -29,11 +29,11 @@
  }
  else if ( string [ 0 ] == '\"' && string [ strlen ( string ) - 1 ] == '\"' ) {
  p = strchr ( string + 1 , '\"' ) ;
  * p = '\0' ;
  fop -> op . test . string = ( u_char * ) strdup ( string + 1 ) ;
- fop -> op . test . slen = strescape ( ( char * ) fop -> op . test . string , ( char * ) fop -> op . test . string ) ;
+ fop -> op . test . slen = strescape ( ( char * ) fop -> op . test . string , ( char * ) fop -> op . test . string , strlen ( fop -> op . test . string ) + 1 ) ;
  return E_SUCCESS ;
  }
  else if ( isalpha ( ( int ) string [ 0 ] ) ) {
  return get_constant ( string , & fop -> op . test . value ) ;
  }
```
