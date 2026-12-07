# ReVeal Stage 1 Candidates — Batch 04/23 (n=35)

Review every pair strictly on actual code diff (`vulnerable_id` -> `patched_id`).

## reveal_clean_2607_17171
- **IDs**: `reveal:train:2607` -> `reveal:train:17171` | **func**: `remoteStreamHandleRead` | **project**: `debian` | **sim**: 0.9886 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:2607
+++ reveal:train:17171
@@ -10,11 +10,11 @@
  ret = 0 ;
  }
  else if ( ret < 0 ) {
  remote_error rerr ;
  memset ( & rerr , 0 , sizeof rerr ) ;
- remoteDispatchConnError ( & rerr , NULL ) ;
+ remoteDispatchError ( & rerr ) ;
  ret = remoteSerializeStreamError ( client , & rerr , stream -> procedure , stream -> serial ) ;
  }
  else {
  stream -> tx = 0 ;
  if ( ret == 0 ) stream -> recvEOF = 1 ;
```

## reveal_clean_2610_3988
- **IDs**: `reveal:train:2610` -> `reveal:train:3988` | **func**: `mpc8_decode_frame` | **project**: `debian` | **sim**: 0.9994 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:2610
+++ reveal:train:3988
@@ -8,11 +8,11 @@
  Band * bands = c -> bands ;
  int off ;
  int maxband , keyframe ;
  int last [ 2 ] ;
  frame -> nb_samples = MPC_FRAME_SIZE ;
- if ( ( res = ff_get_buffer ( avctx , frame ) ) < 0 ) {
+ if ( ( res = ff_get_buffer ( avctx , frame , 0 ) ) < 0 ) {
  av_log ( avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return res ;
  }
  keyframe = c -> cur_frame == 0 ;
  if ( keyframe ) {
```

## reveal_clean_2633_3315
- **IDs**: `reveal:train:2633` -> `reveal:train:3315` | **func**: `vp9_append_sub8x8_mvs_for_idx` | **project**: `chrome` | **sim**: 0.9971 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:2633
+++ reveal:train:3315
@@ -1,8 +1,8 @@
 void vp9_append_sub8x8_mvs_for_idx ( VP9_COMMON * cm , MACROBLOCKD * xd , const TileInfo * const tile , int block , int ref , int mi_row , int mi_col , int_mv * nearest , int_mv * near ) {
  int_mv mv_list [ MAX_MV_REF_CANDIDATES ] ;
- MODE_INFO * const mi = xd -> mi [ 0 ] ;
+ MODE_INFO * const mi = xd -> mi [ 0 ] . src_mi ;
  b_mode_info * bmi = mi -> bmi ;
  int n ;
  assert ( MAX_MV_REF_CANDIDATES == 2 ) ;
  find_mv_refs_idx ( cm , xd , tile , mi , mi -> mbmi . ref_frame [ ref ] , mv_list , block , mi_row , mi_col ) ;
  near -> as_int = 0 ;
```

## reveal_clean_2638_9186
- **IDs**: `reveal:train:2638` -> `reveal:train:9186` | **func**: `vga_draw_line16_le` | **project**: `debian` | **sim**: 0.9138 | **n_edits**: 5 | **sig_changed**: True | **old_acc**: False (call_target_changed)
- **before_sig**: `static void vga_draw_line16_le ( VGACommonState * s1 , uint8_t * d , const uint8_t * s , int width )`
- **after_sig**: `static void vga_draw_line16_le ( VGACommonState * vga , uint8_t * d , uint32_t addr , int width )`
```diff
--- reveal:train:2638
+++ reveal:train:9186
@@ -1,15 +1,15 @@
-static void vga_draw_line16_le ( VGACommonState * s1 , uint8_t * d , const uint8_t * s , int width ) {
+static void vga_draw_line16_le ( VGACommonState * vga , uint8_t * d , uint32_t addr , int width ) {
  int w ;
  uint32_t v , r , g , b ;
  w = width ;
  do {
- v = lduw_le_p ( ( void * ) s ) ;
+ v = vga_read_word_le ( vga , addr ) ;
  r = ( v >> 8 ) & 0xf8 ;
  g = ( v >> 3 ) & 0xfc ;
  b = ( v << 3 ) & 0xf8 ;
  ( ( uint32_t * ) d ) [ 0 ] = rgb_to_pixel32 ( r , g , b ) ;
- s += 2 ;
+ addr += 2 ;
  d += 4 ;
  }
  while ( -- w != 0 ) ;
  }
```

## reveal_clean_2681_17040
- **IDs**: `reveal:train:2681` -> `reveal:train:17040` | **func**: `event_base_new` | **project**: `chrome` | **sim**: 0.9795 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:2681
+++ reveal:train:17040
@@ -1,9 +1,11 @@
 struct event_base * event_base_new ( void ) {
  int i ;
  struct event_base * base ;
  if ( ( base = calloc ( 1 , sizeof ( struct event_base ) ) ) == NULL ) event_err ( 1 , "%s: calloc" , __func__ ) ;
+ event_sigcb = NULL ;
+ event_gotsig = 0 ;
  gettime ( base , & base -> event_tv ) ;
  min_heap_ctor ( & base -> timeheap ) ;
  TAILQ_INIT ( & base -> eventqueue ) ;
  base -> sig . ev_signal_pair [ 0 ] = - 1 ;
  base -> sig . ev_signal_pair [ 1 ] = - 1 ;
```

## reveal_clean_2711_3662
- **IDs**: `reveal:train:2711` -> `reveal:train:3662` | **func**: `handle_raw_ping` | **project**: `debian` | **sim**: 0.932 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (null_check)
```diff
--- reveal:train:2711
+++ reveal:train:3662
@@ -1,9 +1,10 @@
 static void handle_raw_ping ( struct query * q , int dns_fd , int userid ) {
- if ( check_user_and_ip ( userid , q ) != 0 ) {
+ if ( check_authenticated_user_and_ip ( userid , q ) != 0 ) {
  return ;
  }
+ if ( ! users [ userid ] . authenticated_raw ) return ;
  users [ userid ] . last_pkt = time ( NULL ) ;
  memcpy ( & ( users [ userid ] . q ) , q , sizeof ( struct query ) ) ;
  if ( debug >= 1 ) {
  fprintf ( stderr , "IN ping raw, from user %d\n" , userid ) ;
  }
```

## reveal_clean_2726_3546
- **IDs**: `reveal:train:2726` -> `reveal:train:3546` | **func**: `asf_write_packet` | **project**: `debian` | **sim**: 0.9271 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:2726
+++ reveal:train:3546
@@ -12,10 +12,14 @@
  codec = s -> streams [ pkt -> stream_index ] -> codec ;
  stream = & asf -> streams [ pkt -> stream_index ] ;
  if ( codec -> codec_type == AVMEDIA_TYPE_AUDIO ) flags &= ~ AV_PKT_FLAG_KEY ;
  pts = ( pkt -> pts != AV_NOPTS_VALUE ) ? pkt -> pts : pkt -> dts ;
  av_assert0 ( pts != AV_NOPTS_VALUE ) ;
+ if ( pts < - PREROLL_TIME || pts > ( INT_MAX - 3 ) / 10000LL * ASF_INDEXED_INTERVAL - PREROLL_TIME ) {
+ av_log ( s , AV_LOG_ERROR , "input pts %" PRId64 " is invalid\n" , pts ) ;
+ return AVERROR ( EINVAL ) ;
+ }
  pts *= 10000 ;
  asf -> duration = FFMAX ( asf -> duration , pts + pkt -> duration * 10000 ) ;
  packet_number = asf -> nb_packets ;
  put_frame ( s , stream , s -> streams [ pkt -> stream_index ] , pkt -> dts , pkt -> data , pkt -> size , flags ) ;
  start_sec = ( int ) ( ( PREROLL_TIME * 10000 + pts + ASF_INDEXED_INTERVAL - 1 ) / ASF_INDEXED_INTERVAL ) ;
```

## reveal_clean_2755_10046
- **IDs**: `reveal:train:2755` -> `reveal:train:10046` | **func**: `kvm_get_msrs` | **project**: `debian` | **sim**: 0.9941 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (condition_added)
```diff
--- reveal:train:2755
+++ reveal:train:10046
@@ -41,10 +41,13 @@
  if ( has_msr_xss ) {
  kvm_msr_entry_add ( cpu , MSR_IA32_XSS , 0 ) ;
  }
  if ( has_msr_spec_ctrl ) {
  kvm_msr_entry_add ( cpu , MSR_IA32_SPEC_CTRL , 0 ) ;
+ }
+ if ( has_msr_virt_ssbd ) {
+ kvm_msr_entry_add ( cpu , MSR_VIRT_SSBD , 0 ) ;
  }
  if ( ! env -> tsc_valid ) {
  kvm_msr_entry_add ( cpu , MSR_IA32_TSC , 0 ) ;
  env -> tsc_valid = ! runstate_is_running ( ) ;
  }
@@ -331,10 +334,12 @@
  env -> mtrr_var [ MSR_MTRRphysIndex ( index ) ] . base = msrs [ i ] . data ;
  }
  break ;
  case MSR_IA32_SPEC_CTRL : env -> spec_ctrl = msrs [ i ] . data ;
  break ;
+ case MSR_VIRT_SSBD : env -> virt_ssbd = msrs [ i ] . data ;
+ break ;
  case MSR_IA32_RTIT_CTL : env -> msr_rtit_ctrl = msrs [ i ] . data ;
  break ;
  case MSR_IA32_RTIT_STATUS : env -> msr_rtit_status = msrs [ i ] . data ;
  break ;
  case MSR_IA32_RTIT_OUTPUT_BASE : env -> msr_rtit_output_base = msrs [ i ] . data ;
```

## reveal_clean_2777_6862
- **IDs**: `reveal:train:2777` -> `reveal:train:6862` | **func**: `metakey_h` | **project**: `debian` | **sim**: 0.9691 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:2777
+++ reveal:train:6862
@@ -43,11 +43,12 @@
  }
  c -> inbudget = byte_budget ( c -> incipher ) ;
  c -> status . decryptin = true ;
  }
  else {
- c -> incipher = NULL ;
+ logger ( LOG_ERR , "%s (%s) uses null cipher!" , c -> name , c -> hostname ) ;
+ return false ;
  }
  c -> inmaclength = maclength ;
  if ( digest ) {
  c -> indigest = EVP_get_digestbynid ( digest ) ;
  if ( ! c -> indigest ) {
@@ -58,11 +59,12 @@
  logger ( LOG_ERR , "%s (%s) uses bogus MAC length!" , c -> name , c -> hostname ) ;
  return false ;
  }
  }
  else {
- c -> indigest = NULL ;
+ logger ( LOG_ERR , "%s (%s) uses null digest!" , c -> name , c -> hostname ) ;
+ return false ;
  }
  c -> incompression = compression ;
  c -> allow_request = CHALLENGE ;
  return send_challenge ( c ) ;
  }
```

## reveal_clean_2851_3768
- **IDs**: `reveal:train:2851` -> `reveal:train:3768` | **func**: `vp9_receive_raw_frame` | **project**: `chrome` | **sim**: 0.9214 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:2851
+++ reveal:train:3768
@@ -4,13 +4,11 @@
  int res = 0 ;
  const int subsampling_x = sd -> uv_width < sd -> y_width ;
  const int subsampling_y = sd -> uv_height < sd -> y_height ;
  check_initial_width ( cpi , subsampling_x , subsampling_y ) ;
  vpx_usec_timer_start ( & timer ) ;
- # if CONFIG_SPATIAL_SVC if ( is_two_pass_svc ( cpi ) ) res = vp9_svc_lookahead_push ( cpi , cpi -> lookahead , sd , time_stamp , end_time , frame_flags ) ;
- else # endif res = vp9_lookahead_push ( cpi -> lookahead , sd , time_stamp , end_time , frame_flags ) ;
- if ( res ) res = - 1 ;
+ if ( vp9_lookahead_push ( cpi -> lookahead , sd , time_stamp , end_time , frame_flags ) ) res = - 1 ;
  vpx_usec_timer_mark ( & timer ) ;
  cpi -> time_receive_data += vpx_usec_timer_elapsed ( & timer ) ;
  if ( ( cm -> profile == PROFILE_0 || cm -> profile == PROFILE_2 ) && ( subsampling_x != 1 || subsampling_y != 1 ) ) {
  vpx_internal_error ( & cm -> error , VPX_CODEC_INVALID_PARAM , "Non-4:2:0 color space requires profile 1 or 3" ) ;
  res = - 1 ;
```

## reveal_clean_2869_1788
- **IDs**: `reveal:train:2869` -> `reveal:train:1788` | **func**: `evhttp_parse_response_line` | **project**: `chrome` | **sim**: 0.974 | **n_edits**: 4 | **sig_changed**: False | **old_acc**: True (boundary_condition)
```diff
--- reveal:train:2869
+++ reveal:train:1788
@@ -1,14 +1,13 @@
 static int evhttp_parse_response_line ( struct evhttp_request * req , char * line ) {
  char * protocol ;
  char * number ;
- char * readable ;
+ const char * readable = "" ;
  protocol = strsep ( & line , " " ) ;
  if ( line == NULL ) return ( - 1 ) ;
  number = strsep ( & line , " " ) ;
- if ( line == NULL ) return ( - 1 ) ;
- readable = line ;
+ if ( line != NULL ) readable = line ;
  if ( strcmp ( protocol , "HTTP/1.0" ) == 0 ) {
  req -> major = 1 ;
  req -> minor = 0 ;
  }
  else if ( strcmp ( protocol , "HTTP/1.1" ) == 0 ) {
```

## reveal_clean_2906_17052
- **IDs**: `reveal:train:2906` -> `reveal:train:17052` | **func**: `parseSCUSCPRole` | **project**: `debian` | **sim**: 0.9147 | **n_edits**: 6 | **sig_changed**: False | **old_acc**: True (size_clamped)
```diff
--- reveal:train:2906
+++ reveal:train:17052
@@ -8,12 +8,14 @@
  EXTRACT_SHORT_BIG ( buf , UIDLength ) ;
  buf += 2 ;
  if ( availData - 4 < role -> length ) return makeLengthError ( "SCU-SCP role list" , availData , 0 , role -> length ) ;
  if ( role -> length < 4 ) return makeLengthError ( "SCU-SCP role list UID" , role -> length , 4 ) ;
  if ( role -> length - 4 < UIDLength ) return makeLengthError ( "SCU-SCP role list UID" , role -> length , 0 , UIDLength ) ;
- ( void ) memcpy ( role -> SOPClassUID , buf , UIDLength ) ;
- role -> SOPClassUID [ UIDLength ] = '\0' ;
+ OFStandard : : strlcpy ( role -> SOPClassUID , ( char * ) buf , sizeof ( role -> SOPClassUID ) ) ;
+ if ( UIDLength > sizeof ( role -> SOPClassUID ) ) {
+ DCMNET_WARN ( "Provided role SOP Class UID " << role -> SOPClassUID << " is shorter than its announced length " << UIDLength << " (ignored)" ) ;
+ }
  buf += UIDLength ;
  role -> SCURole = * buf ++ ;
  role -> SCPRole = * buf ++ ;
  * length = 2 + 2 + role -> length ;
  DCMNET_TRACE ( "Subitem parse: Type " << STD_NAMESPACE hex << STD_NAMESPACE setfill ( '0' ) << STD_NAMESPACE setw ( 2 ) << ( unsigned int ) role -> type << STD_NAMESPACE dec << ", Length " << STD_NAMESPACE setw ( 4 ) << ( int ) role -> length << ", Content: " << role -> SOPClassUID << " " << ( int ) role -> SCURole << " " << ( int ) role -> SCPRole ) ;
```

## reveal_clean_2916_3961
- **IDs**: `reveal:train:2916` -> `reveal:train:3961` | **func**: `vp9_iht4x4_add` | **project**: `chrome` | **sim**: 0.9808 | **n_edits**: 1 | **sig_changed**: True | **old_acc**: False (rename)
- **before_sig**: `void vp9_iht4x4_add ( TX_TYPE tx_type , const int16_t * input , uint8_t * dest , int stride , int eob )`
- **after_sig**: `void vp9_iht4x4_add ( TX_TYPE tx_type , const tran_low_t * input , uint8_t * dest , int stride , int eob )`
```diff
--- reveal:train:2916
+++ reveal:train:3961
@@ -1,4 +1,4 @@
-void vp9_iht4x4_add ( TX_TYPE tx_type , const int16_t * input , uint8_t * dest , int stride , int eob ) {
+void vp9_iht4x4_add ( TX_TYPE tx_type , const tran_low_t * input , uint8_t * dest , int stride , int eob ) {
  if ( tx_type == DCT_DCT ) vp9_idct4x4_add ( input , dest , stride , eob ) ;
  else vp9_iht4x4_16_add ( input , dest , stride , tx_type ) ;
  }
```

## reveal_clean_2943_8762
- **IDs**: `reveal:train:2943` -> `reveal:train:8762` | **func**: `cpu_signal` | **project**: `debian` | **sim**: 0.8627 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:2943
+++ reveal:train:8762
@@ -1,6 +1,6 @@
 static void cpu_signal ( int sig ) {
- if ( cpu_single_env ) {
- cpu_exit ( ENV_GET_CPU ( cpu_single_env ) ) ;
+ if ( current_cpu ) {
+ cpu_exit ( current_cpu ) ;
  }
  exit_request = 1 ;
  }
```

## reveal_clean_2951_11462
- **IDs**: `reveal:train:2951` -> `reveal:train:11462` | **func**: `create_directory_config` | **project**: `debian` | **sim**: 0.9949 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:2951
+++ reveal:train:11462
@@ -81,7 +81,8 @@
  dcfg -> crypto_hash_href_pm = NOT_SET ;
  dcfg -> crypto_hash_faction_pm = NOT_SET ;
  dcfg -> crypto_hash_location_pm = NOT_SET ;
  dcfg -> crypto_hash_iframesrc_pm = NOT_SET ;
  dcfg -> crypto_hash_framesrc_pm = NOT_SET ;
+ dcfg -> xml_external_entity = NOT_SET ;
  return dcfg ;
  }
```

## reveal_clean_2967_465
- **IDs**: `reveal:train:2967` -> `reveal:train:465` | **func**: `ossl_cipher_pkcs5_keyivgen` | **project**: `debian` | **sim**: 0.9815 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:2967
+++ reveal:train:465
@@ -16,7 +16,8 @@
  GetCipher ( self , ctx ) ;
  EVP_BytesToKey ( EVP_CIPHER_CTX_cipher ( ctx ) , digest , salt , ( unsigned char * ) RSTRING_PTR ( vpass ) , RSTRING_LENINT ( vpass ) , iter , key , iv ) ;
  if ( EVP_CipherInit_ex ( ctx , NULL , NULL , key , iv , - 1 ) != 1 ) ossl_raise ( eCipherError , NULL ) ;
  OPENSSL_cleanse ( key , sizeof key ) ;
  OPENSSL_cleanse ( iv , sizeof iv ) ;
+ rb_ivar_set ( self , id_key_set , Qtrue ) ;
  return Qnil ;
  }
```

## reveal_clean_2975_8828
- **IDs**: `reveal:train:2975` -> `reveal:train:8828` | **func**: `vp9_pick_filter_level` | **project**: `chrome` | **sim**: 0.9882 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:2975
+++ reveal:train:8828
@@ -6,11 +6,11 @@
  lf -> filter_level = 0 ;
  }
  else if ( method >= LPF_PICK_FROM_Q ) {
  const int min_filter_level = 0 ;
  const int max_filter_level = get_max_filter_level ( cpi ) ;
- const int q = vp9_ac_quant ( cm -> base_qindex , 0 ) ;
+ const int q = vp9_ac_quant ( cm -> base_qindex , 0 , cm -> bit_depth ) ;
  int filt_guess = ROUND_POWER_OF_TWO ( q * 20723 + 1015158 , 18 ) ;
  if ( cm -> frame_type == KEY_FRAME ) filt_guess -= 4 ;
  lf -> filter_level = clamp ( filt_guess , min_filter_level , max_filter_level ) ;
  }
  else {
```

## reveal_clean_2991_15220
- **IDs**: `reveal:train:2991` -> `reveal:train:15220` | **func**: `pchip_read` | **project**: `debian` | **sim**: 0.9787 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: False (call_removed)
```diff
--- reveal:train:2991
+++ reveal:train:15220
@@ -1,8 +1,7 @@
 static uint64_t pchip_read ( void * opaque , hwaddr addr , unsigned size ) {
  TyphoonState * s = opaque ;
- CPUState * cs ;
  uint64_t ret = 0 ;
  if ( addr & 4 ) {
  return s -> latch_tmp ;
  }
  switch ( addr ) {
@@ -37,12 +36,11 @@
  case 0x0400 : break ;
  case 0x0440 : break ;
  case 0x0480 : break ;
  case 0x04c0 : break ;
  case 0x0500 : case 0x0540 : case 0x0800 : break ;
- default : cs = CPU ( alpha_env_get_cpu ( cpu_single_env ) ) ;
- cpu_unassigned_access ( cs , addr , false , false , 0 , size ) ;
+ default : cpu_unassigned_access ( current_cpu , addr , false , false , 0 , size ) ;
  return - 1 ;
  }
  s -> latch_tmp = ret >> 32 ;
  return ret ;
  }
```

## reveal_clean_3042_8083
- **IDs**: `reveal:train:3042` -> `reveal:train:8083` | **func**: `copy_backptr` | **project**: `debian` | **sim**: 0.9216 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:3042
+++ reveal:train:8083
@@ -1,7 +1,11 @@
 static inline void copy_backptr ( LZOContext * c , int back , int cnt ) {
  register uint8_t * dst = c -> out ;
+ if ( cnt <= 0 ) {
+ c -> error |= AV_LZO_ERROR ;
+ return ;
+ }
  if ( dst - c -> out_start < back ) {
  c -> error |= AV_LZO_INVALID_BACKPTR ;
  return ;
  }
  if ( cnt > c -> out_end - dst ) {
```

## reveal_clean_3049_7834
- **IDs**: `reveal:train:3049` -> `reveal:train:7834` | **func**: `http_suite` | **project**: `chrome` | **sim**: 0.9467 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:3049
+++ reveal:train:7834
@@ -5,13 +5,15 @@
  http_basic_test ( ) ;
  http_connection_test ( 0 ) ;
  http_connection_test ( 1 ) ;
  http_close_detection ( 0 ) ;
  http_close_detection ( 1 ) ;
+ http_bad_request ( ) ;
  http_post_test ( ) ;
  http_failure_test ( ) ;
  http_highport_test ( ) ;
  http_dispatcher_test ( ) ;
  http_multi_line_header_test ( ) ;
  http_negative_content_length_test ( ) ;
  http_chunked_test ( ) ;
+ http_terminate_chunked_test ( ) ;
  }
```

## reveal_clean_3099_1771
- **IDs**: `reveal:train:3099` -> `reveal:train:1771` | **func**: `DecodeAsn1DerOctetString` | **project**: `debian` | **sim**: 0.9672 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:3099
+++ reveal:train:1771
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
  a -> type = ASN1_OCTETSTRING ;
  a -> strlen = length ;
  a -> str = SCMalloc ( length + 1 ) ;
```

## reveal_clean_3149_2670
- **IDs**: `reveal:train:3149` -> `reveal:train:2670` | **func**: `_zip_cdir_new` | **project**: `debian` | **sim**: 0.922 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (cast_added)
```diff
--- reveal:train:3149
+++ reveal:train:2670
@@ -2,11 +2,11 @@
  struct zip_cdir * cd ;
  if ( ( cd = ( struct zip_cdir * ) malloc ( sizeof ( * cd ) ) ) == NULL ) {
  _zip_error_set ( error , ZIP_ER_MEMORY , 0 ) ;
  return NULL ;
  }
- if ( ( cd -> entry = ( struct zip_dirent * ) malloc ( sizeof ( * ( cd -> entry ) ) * nentry ) ) == NULL ) {
+ if ( nentry > ( ( size_t ) - 1 ) / sizeof ( * ( cd -> entry ) ) || ( cd -> entry = ( struct zip_dirent * ) malloc ( sizeof ( * ( cd -> entry ) ) * ( size_t ) nentry ) ) == NULL ) {
  _zip_error_set ( error , ZIP_ER_MEMORY , 0 ) ;
  free ( cd ) ;
  return NULL ;
  }
  cd -> nentry = nentry ;
```

## reveal_clean_3171_16362
- **IDs**: `reveal:train:3171` -> `reveal:train:16362` | **func**: `ssl3_send_finished` | **project**: `debian` | **sim**: 0.9834 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (null_check)
```diff
--- reveal:train:3171
+++ reveal:train:16362
@@ -4,10 +4,11 @@
  unsigned long l ;
  if ( s -> state == a ) {
  d = ( unsigned char * ) s -> init_buf -> data ;
  p = & ( d [ 4 ] ) ;
  i = s -> method -> ssl3_enc -> final_finish_mac ( s , sender , slen , s -> s3 -> tmp . finish_md ) ;
+ if ( i == 0 ) return 0 ;
  s -> s3 -> tmp . finish_md_len = i ;
  memcpy ( p , s -> s3 -> tmp . finish_md , i ) ;
  p += i ;
  l = i ;
  if ( s -> type == SSL_ST_CONNECT ) {
```

## reveal_clean_3194_15680
- **IDs**: `reveal:train:3194` -> `reveal:train:15680` | **func**: `libopus_decode` | **project**: `debian` | **sim**: 0.995 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:3194
+++ reveal:train:15680
@@ -1,11 +1,11 @@
 static int libopus_decode ( AVCodecContext * avc , void * data , int * got_frame_ptr , AVPacket * pkt ) {
  struct libopus_context * opus = avc -> priv_data ;
  AVFrame * frame = data ;
  int ret , nb_samples ;
  frame -> nb_samples = MAX_FRAME_SIZE ;
- ret = ff_get_buffer ( avc , frame ) ;
+ ret = ff_get_buffer ( avc , frame , 0 ) ;
  if ( ret < 0 ) {
  av_log ( avc , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  if ( avc -> sample_fmt == AV_SAMPLE_FMT_S16 ) nb_samples = opus_multistream_decode ( opus -> dec , pkt -> data , pkt -> size , ( opus_int16 * ) frame -> data [ 0 ] , frame -> nb_samples , 0 ) ;
```

## reveal_clean_3209_1966
- **IDs**: `reveal:train:3209` -> `reveal:train:1966` | **func**: `gdev_x_open` | **project**: `debian` | **sim**: 0.997 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (null_check)
```diff
--- reveal:train:3209
+++ reveal:train:1966
@@ -139,11 +139,14 @@
  xdev -> vinfo = XGetVisualInfo ( xdev -> dpy , VisualIDMask , & xvinfo , & nitems ) ;
  if ( xdev -> vinfo == NULL ) {
  emprintf ( xdev -> memory , "Cannot get XVisualInfo.\n" ) ;
  return_error ( gs_error_ioerror ) ;
  }
+ if ( ! x_error_handler . set ) {
  x_error_handler . orighandler = XSetErrorHandler ( x_catch_free_colors ) ;
+ x_error_handler . set = True ;
+ }
  XtToolkitInitialize ( ) ;
  app_con = XtCreateApplicationContext ( ) ;
  XtAppSetFallbackResources ( app_con , gdev_x_fallback_resources ) ;
  dpy = XtOpenDisplay ( app_con , NULL , "ghostscript" , "Ghostscript" , NULL , 0 , & zero , NULL ) ;
  toplevel = XtAppCreateShell ( NULL , "Ghostscript" , applicationShellWidgetClass , dpy , NULL , 0 ) ;
```

## reveal_clean_3225_17533
- **IDs**: `reveal:train:3225` -> `reveal:train:17533` | **func**: `pass1` | **project**: `chrome` | **sim**: 0.9906 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (rename)
```diff
--- reveal:train:3225
+++ reveal:train:17533
@@ -10,13 +10,13 @@
  writer = vpx_video_writer_open ( outfile_name , kContainerIVF , & info ) ;
  if ( ! writer ) die ( "Failed to open %s for writing" , outfile_name ) ;
  if ( vpx_codec_enc_init ( & codec , encoder -> codec_interface ( ) , cfg , 0 ) ) die_codec ( & codec , "Failed to initialize encoder" ) ;
  while ( vpx_img_read ( raw , infile ) ) {
  ++ frame_count ;
- encode_frame ( & codec , raw , frame_count , 1 , 0 , VPX_DL_BEST_QUALITY , writer ) ;
+ encode_frame ( & codec , raw , frame_count , 1 , 0 , VPX_DL_GOOD_QUALITY , writer ) ;
  }
- while ( encode_frame ( & codec , NULL , - 1 , 1 , 0 , VPX_DL_BEST_QUALITY , writer ) ) {
+ while ( encode_frame ( & codec , NULL , - 1 , 1 , 0 , VPX_DL_GOOD_QUALITY , writer ) ) {
  }
  printf ( "\n" ) ;
  if ( vpx_codec_destroy ( & codec ) ) die_codec ( & codec , "Failed to destroy codec." ) ;
  vpx_video_writer_close ( writer ) ;
  printf ( "Pass 1 complete. Processed %d frames.\n" , frame_count ) ;
```

## reveal_clean_3237_12181
- **IDs**: `reveal:train:3237` -> `reveal:train:12181` | **func**: `roq_encode_frame` | **project**: `debian` | **sim**: 0.9922 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:3237
+++ reveal:train:12181
@@ -11,11 +11,11 @@
  return ret ;
  }
  enc -> out_buf = pkt -> data ;
  if ( enc -> framesSinceKeyframe == avctx -> gop_size ) enc -> framesSinceKeyframe = 0 ;
  if ( enc -> first_frame ) {
- if ( ff_get_buffer ( avctx , enc -> current_frame ) || ff_get_buffer ( avctx , enc -> last_frame ) ) {
+ if ( ff_get_buffer ( avctx , enc -> current_frame , 0 ) || ff_get_buffer ( avctx , enc -> last_frame , 0 ) ) {
  av_log ( avctx , AV_LOG_ERROR , " RoQ: get_buffer() failed\n" ) ;
  return - 1 ;
  }
  roq_write_video_info_chunk ( enc ) ;
  enc -> first_frame = 0 ;
```

## reveal_clean_3274_11744
- **IDs**: `reveal:train:3274` -> `reveal:train:11744` | **func**: `http_parser_parse_req` | **project**: `debian` | **sim**: 0.9883 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:3274
+++ reveal:train:11744
@@ -64,10 +64,13 @@
  return PARSE_RESULT_ERROR ;
  }
  ParseResult ret = mime_parser_parse ( & parser -> m_mime_parser , heap , hh -> m_fields_impl , start , end , must_copy_strings , eof ) ;
  if ( ret == PARSE_RESULT_DONE ) {
  ret = validate_hdr_host ( hh ) ;
+ }
+ if ( ret == PARSE_RESULT_DONE ) {
+ ret = validate_hdr_content_length ( heap , hh ) ;
  }
  return ret ;
  }
  # endif slow_case : method_start = nullptr ;
  method_end = nullptr ;
@@ -185,9 +188,12 @@
  parser -> m_parsing_http = false ;
  ParseResult ret = mime_parser_parse ( & parser -> m_mime_parser , heap , hh -> m_fields_impl , start , end , must_copy_strings , eof ) ;
  if ( ret == PARSE_RESULT_DONE ) {
  ret = validate_hdr_host ( hh ) ;
  }
+ if ( ret == PARSE_RESULT_DONE ) {
+ ret = validate_hdr_content_length ( heap , hh ) ;
+ }
  return ret ;
  }
  return mime_parser_parse ( & parser -> m_mime_parser , heap , hh -> m_fields_impl , start , end , must_copy_strings , eof ) ;
  }
```

## reveal_clean_3314_7516
- **IDs**: `reveal:train:3314` -> `reveal:train:7516` | **func**: `await_reference_mb_row` | **project**: `debian` | **sim**: 0.9775 | **n_edits**: 2 | **sig_changed**: False | **old_acc**: False (variable_changed)
```diff
--- reveal:train:3314
+++ reveal:train:7516
@@ -1,7 +1,7 @@
 static void await_reference_mb_row ( H264Context * const h , Picture * ref , int mb_y ) {
- int ref_field = ref -> f . reference - 1 ;
+ int ref_field = ref -> reference - 1 ;
  int ref_field_picture = ref -> field_picture ;
  int ref_height = 16 * h -> mb_height >> ref_field_picture ;
  if ( ! HAVE_THREADS || ! ( h -> avctx -> active_thread_type & FF_THREAD_FRAME ) ) return ;
- ff_thread_await_progress ( & ref -> f , FFMIN ( 16 * mb_y >> ref_field_picture , ref_height - 1 ) , ref_field_picture && ref_field ) ;
+ ff_thread_await_progress ( & ref -> tf , FFMIN ( 16 * mb_y >> ref_field_picture , ref_height - 1 ) , ref_field_picture && ref_field ) ;
  }
```

## reveal_clean_3318_1203
- **IDs**: `reveal:train:3318` -> `reveal:train:1203` | **func**: `tls_finish_handshake` | **project**: `debian` | **sim**: 0.9915 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (call_added)
```diff
--- reveal:train:3318
+++ reveal:train:1203
@@ -31,9 +31,10 @@
  if ( cb != NULL ) cb ( s , SSL_CB_HANDSHAKE_DONE , 1 ) ;
  if ( SSL_IS_DTLS ( s ) ) {
  s -> d1 -> handshake_read_seq = 0 ;
  s -> d1 -> handshake_write_seq = 0 ;
  s -> d1 -> next_handshake_write_seq = 0 ;
+ dtls1_clear_received_buffer ( s ) ;
  }
  }
  return WORK_FINISHED_STOP ;
  }
```

## reveal_clean_3343_992
- **IDs**: `reveal:train:3343` -> `reveal:train:992` | **func**: `mpeg_decode_frame` | **project**: `debian` | **sim**: 0.967 | **n_edits**: 3 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:3343
+++ reveal:train:992
@@ -5,11 +5,12 @@
  AVFrame * picture = data ;
  MpegEncContext * s2 = & s -> mpeg_enc_ctx ;
  av_dlog ( avctx , "fill_buffer\n" ) ;
  if ( buf_size == 0 || ( buf_size == 4 && AV_RB32 ( buf ) == SEQ_END_CODE ) ) {
  if ( s2 -> low_delay == 0 && s2 -> next_picture_ptr ) {
- * picture = s2 -> next_picture_ptr -> f ;
+ int ret = av_frame_ref ( picture , & s2 -> next_picture_ptr -> f ) ;
+ if ( ret < 0 ) return ret ;
  s2 -> next_picture_ptr = NULL ;
  * got_output = 1 ;
  }
  return buf_size ;
  }
```

## reveal_clean_3385_10714
- **IDs**: `reveal:train:3385` -> `reveal:train:10714` | **func**: `fill_slice_long` | **project**: `debian` | **sim**: 0.9985 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (code_modified)
```diff
--- reveal:train:3385
+++ reveal:train:10714
@@ -26,11 +26,11 @@
  i < FF_ARRAY_ELEMS ( slice -> RefPicList [ list ] ) ;
  i ++ ) {
  if ( list < h -> list_count && i < h -> ref_count [ list ] ) {
  const Picture * r = & h -> ref_list [ list ] [ i ] ;
  unsigned plane ;
- fill_picture_entry ( & slice -> RefPicList [ list ] [ i ] , ff_dxva2_get_surface_index ( ctx , r ) , r -> f . reference == PICT_BOTTOM_FIELD ) ;
+ fill_picture_entry ( & slice -> RefPicList [ list ] [ i ] , ff_dxva2_get_surface_index ( ctx , r ) , r -> reference == PICT_BOTTOM_FIELD ) ;
  for ( plane = 0 ;
  plane < 3 ;
  plane ++ ) {
  int w , o ;
  if ( plane == 0 && h -> luma_weight_flag [ list ] ) {
```

## reveal_clean_3402_14052
- **IDs**: `reveal:train:3402` -> `reveal:train:14052` | **func**: `dwarf_elf_object_access_load_section` | **project**: `debian` | **sim**: 0.9333 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: True (bounds_check)
```diff
--- reveal:train:3402
+++ reveal:train:14052
@@ -14,9 +14,13 @@
  data = elf_getdata ( scn , NULL ) ;
  if ( data == NULL ) {
  * error = DW_DLE_MDE ;
  return DW_DLV_ERROR ;
  }
+ if ( ! data -> d_buf ) {
+ * error = DW_DLE_MDE ;
+ return DW_DLV_ERROR ;
+ }
  * section_data = data -> d_buf ;
  }
  return DW_DLV_OK ;
  }
```

## reveal_clean_3423_13750
- **IDs**: `reveal:train:3423` -> `reveal:train:13750` | **func**: `u_printf_ustring_handler` | **project**: `chrome` | **sim**: 0.9784 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (statement_added)
```diff
--- reveal:train:3423
+++ reveal:train:13750
@@ -1,6 +1,7 @@
 static int32_t u_printf_ustring_handler ( const u_printf_stream_handler * handler , void * context , ULocaleBundle * formatBundle , const u_printf_spec_info * info , const ufmt_args * args ) {
+ ( void ) formatBundle ;
  int32_t len , written ;
  const UChar * arg = ( const UChar * ) ( args [ 0 ] . ptrValue ) ;
  if ( arg == NULL ) {
  arg = gNullStr ;
  }
```

## reveal_clean_3442_10511
- **IDs**: `reveal:train:3442` -> `reveal:train:10511` | **func**: `mp_decode_frame` | **project**: `debian` | **sim**: 0.9984 | **n_edits**: 1 | **sig_changed**: False | **old_acc**: False (argument_changed)
```diff
--- reveal:train:3442
+++ reveal:train:10511
@@ -37,11 +37,11 @@
  s -> last_buf_size += i ;
  }
  if ( ! samples ) {
  av_assert0 ( s -> frame != NULL ) ;
  s -> frame -> nb_samples = s -> avctx -> frame_size ;
- if ( ( ret = ff_get_buffer ( s -> avctx , s -> frame ) ) < 0 ) {
+ if ( ( ret = ff_get_buffer ( s -> avctx , s -> frame , 0 ) ) < 0 ) {
  av_log ( s -> avctx , AV_LOG_ERROR , "get_buffer() failed\n" ) ;
  return ret ;
  }
  samples = ( OUT_INT * * ) s -> frame -> extended_data ;
  }
```
